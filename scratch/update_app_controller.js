const fs = require('fs');

const appJsPath = 'js/app.js';
let content = fs.readFileSync(appJsPath, 'utf8');

const startStr = "app.controller('TravelController'";
const endStr = "// Travel Package Detail Controller";

const startIndex = content.indexOf(startStr);
const endIndex = content.indexOf(endStr);

if (startIndex === -1 || endIndex === -1) {
  console.error('Could not find markers in js/app.js', { startIndex, endIndex });
  process.exit(1);
}

const newTravelCtrl = `app.controller('TravelController', ['$scope', '$rootScope', '$location', '$window', '$timeout', function ($scope, $rootScope, $location, $window, $timeout) {
    $window.scrollTo(0, 0);

    var allPackages = ($window.LaviraData && $window.LaviraData.travelPackages) || [];
    $scope.packages = allPackages;
    $scope.illustrations = $window.LaviraData && $window.LaviraData.illustrations;

    $scope.popularDestinations = [
      'Kashmir', 'Goa', 'Kerala', 'Rajasthan', 'Himachal', 'Andaman',
      'Dubai', 'Bali', 'Thailand', 'Singapore', 'Maldives', 'Switzerland'
    ];
    $scope.allThemesList = ['Beach', 'Hills', 'Heritage', 'Honeymoon', 'Family', 'Adventure', 'Luxury'];
    $scope.showAllThemes = false;

    // Collapsible fieldsets (open by default except last two)
    $scope.openFieldsets = {
      duration: true,
      budget: true,
      themes: true,
      hotel: false,
      inclusions: false
    };

    $scope.toggleFieldset = function (key) {
      $scope.openFieldsets[key] = !$scope.openFieldsets[key];
    };

    // Filters state initialization from URL
    var searchParams = $location.search() || {};
    $scope.typeFilter = searchParams.type || 'all';
    $scope.searchQuery = searchParams.q || '';
    $scope.destinationFilter = searchParams.dest || '';
    $scope.durationFilter = searchParams.dur || searchParams.duration || 'all';
    $scope.budgetPreset = searchParams.budget || 'all';
    $scope.budgetMin = searchParams.min ? parseInt(searchParams.min, 10) : 10000;
    $scope.budgetMax = searchParams.max ? parseInt(searchParams.max, 10) : 160000;
    $scope.sortBy = searchParams.sort || 'recommended';

    // Theme selections
    $scope.selectedThemes = {};
    if (searchParams.themes) {
      searchParams.themes.split(',').forEach(function (t) {
        if (t.trim()) $scope.selectedThemes[t.trim()] = true;
      });
    } else if (searchParams.theme && searchParams.theme !== 'all') {
      $scope.selectedThemes[searchParams.theme] = true;
    }

    // Hotel stars selections (3, 4, 5)
    $scope.selectedHotels = {};
    if (searchParams.hotel) {
      searchParams.hotel.split(',').forEach(function (h) {
        var num = parseInt(h.trim(), 10);
        if (num) $scope.selectedHotels[num] = true;
      });
    }

    // Inclusions selections
    $scope.selectedInclusions = {};
    if (searchParams.inc) {
      searchParams.inc.split(',').forEach(function (inc) {
        if (inc.trim()) $scope.selectedInclusions[inc.trim()] = true;
      });
    }

    // Pagination
    $scope.visibleLimit = 9;
    $scope.loadMore = function () {
      $scope.visibleLimit += 9;
    };

    // Mobile filter sheet state
    $scope.isMobileFilterOpen = false;
    $scope.openMobileFilters = function () {
      $scope.isMobileFilterOpen = true;
      if ($window.document && $window.document.body) {
        $window.document.body.style.overflow = 'hidden';
      }
    };
    $scope.closeMobileFilters = function () {
      $scope.isMobileFilterOpen = false;
      if ($window.document && $window.document.body) {
        $window.document.body.style.overflow = '';
      }
    };

    // Search suggestions with debounce
    $scope.suggestions = [];
    $scope.showSuggestions = false;
    var searchTimer = null;

    $scope.onSearchInput = function () {
      if (searchTimer) $timeout.cancel(searchTimer);
      searchTimer = $timeout(function () {
        $scope.updateSuggestions();
        $scope.syncUrl();
      }, 250);
    };

    $scope.updateSuggestions = function () {
      var q = ($scope.searchQuery || '').trim().toLowerCase();
      if (!q || q.length < 2) {
        $scope.suggestions = [];
        $scope.showSuggestions = false;
        return;
      }
      var matches = [];
      $scope.packages.forEach(function (pkg) {
        pkg.destinations.forEach(function (d) {
          if (d.toLowerCase().indexOf(q) !== -1 && matches.indexOf(d) === -1) {
            matches.push(d);
          }
        });
        if (pkg.title.toLowerCase().indexOf(q) !== -1 && matches.indexOf(pkg.title) === -1) {
          matches.push(pkg.title);
        }
      });
      $scope.suggestions = matches.slice(0, 5);
      $scope.showSuggestions = matches.length > 0;
    };

    $scope.selectSuggestion = function (item) {
      $scope.searchQuery = item;
      $scope.showSuggestions = false;
      $scope.syncUrl();
    };

    $scope.clearSearch = function () {
      $scope.searchQuery = '';
      $scope.suggestions = [];
      $scope.showSuggestions = false;
      $scope.syncUrl();
    };

    // Popular destination pill toggle
    $scope.togglePopularDestination = function (dest) {
      if ($scope.destinationFilter === dest) {
        $scope.destinationFilter = '';
      } else {
        $scope.destinationFilter = dest;
      }
      $scope.syncUrl();
    };

    // Type tab toggle
    $scope.setTypeFilter = function (type) {
      $scope.typeFilter = type;
      $scope.syncUrl();
    };

    // Duration filter toggle
    $scope.setDurationFilter = function (dur) {
      $scope.durationFilter = dur;
      $scope.syncUrl();
    };

    // Budget preset toggle
    $scope.setBudgetPreset = function (preset) {
      $scope.budgetPreset = preset;
      if (preset === 'under-25k') {
        $scope.budgetMin = 10000;
        $scope.budgetMax = 25000;
      } else if (preset === '25k-50k') {
        $scope.budgetMin = 25000;
        $scope.budgetMax = 50000;
      } else if (preset === '50k-100k') {
        $scope.budgetMin = 50000;
        $scope.budgetMax = 100000;
      } else if (preset === '100k+') {
        $scope.budgetMin = 100000;
        $scope.budgetMax = 160000;
      } else if (preset === 'all') {
        $scope.budgetMin = 10000;
        $scope.budgetMax = 160000;
      }
      $scope.syncUrl();
    };

    $scope.onBudgetRangeChange = function () {
      $scope.budgetPreset = 'custom';
      var minVal = parseInt($scope.budgetMin, 10) || 10000;
      var maxVal = parseInt($scope.budgetMax, 10) || 160000;
      if (minVal > maxVal) {
        var temp = minVal;
        minVal = maxVal;
        maxVal = temp;
      }
      $scope.budgetMin = minVal;
      $scope.budgetMax = maxVal;
      $scope.syncUrl();
    };

    // Theme toggle
    $scope.toggleTheme = function (theme) {
      if ($scope.selectedThemes[theme]) {
        delete $scope.selectedThemes[theme];
      } else {
        $scope.selectedThemes[theme] = true;
      }
      $scope.syncUrl();
    };

    // Hotel star toggle
    $scope.toggleHotel = function (star) {
      if ($scope.selectedHotels[star]) {
        delete $scope.selectedHotels[star];
      } else {
        $scope.selectedHotels[star] = true;
      }
      $scope.syncUrl();
    };

    // Inclusion toggle
    $scope.toggleInclusion = function (inc) {
      if ($scope.selectedInclusions[inc]) {
        delete $scope.selectedInclusions[inc];
      } else {
        $scope.selectedInclusions[inc] = true;
      }
      $scope.syncUrl();
    };

    // URL sync
    $scope.syncUrl = function () {
      $scope.visibleLimit = 9;
      var params = {};
      if ($scope.typeFilter && $scope.typeFilter !== 'all') params.type = $scope.typeFilter;
      if ($scope.searchQuery && $scope.searchQuery.trim()) params.q = $scope.searchQuery.trim();
      if ($scope.destinationFilter) params.dest = $scope.destinationFilter;
      if ($scope.durationFilter && $scope.durationFilter !== 'all') params.dur = $scope.durationFilter;
      if ($scope.budgetPreset && $scope.budgetPreset !== 'all') params.budget = $scope.budgetPreset;
      if ($scope.budgetMin && $scope.budgetMin > 10000) params.min = $scope.budgetMin;
      if ($scope.budgetMax && $scope.budgetMax < 160000) params.max = $scope.budgetMax;

      var activeThemes = Object.keys($scope.selectedThemes).filter(function (t) { return $scope.selectedThemes[t]; });
      if (activeThemes.length > 0) params.themes = activeThemes.join(',');

      var activeHotels = Object.keys($scope.selectedHotels).filter(function (h) { return $scope.selectedHotels[h]; });
      if (activeHotels.length > 0) params.hotel = activeHotels.join(',');

      var activeInc = Object.keys($scope.selectedInclusions).filter(function (i) { return $scope.selectedInclusions[i]; });
      if (activeInc.length > 0) params.inc = activeInc.join(',');

      if ($scope.sortBy && $scope.sortBy !== 'recommended') params.sort = $scope.sortBy;

      $location.search(params);
    };

    // Reset all filters
    $scope.clearFilters = function () {
      $scope.typeFilter = 'all';
      $scope.searchQuery = '';
      $scope.destinationFilter = '';
      $scope.durationFilter = 'all';
      $scope.budgetPreset = 'all';
      $scope.budgetMin = 10000;
      $scope.budgetMax = 160000;
      $scope.selectedThemes = {};
      $scope.selectedHotels = {};
      $scope.selectedInclusions = {};
      $scope.sortBy = 'recommended';
      $scope.visibleLimit = 9;
      $scope.syncUrl();
    };

    // Match package against a filter state
    function matchPackage(pkg, criteria) {
      if (criteria.type && criteria.type !== 'all' && pkg.type !== criteria.type) return false;

      if (criteria.dest) {
        var dQuery = criteria.dest.toLowerCase();
        var dMatch = pkg.title.toLowerCase().indexOf(dQuery) !== -1 ||
          pkg.destinations.some(function (d) { return d.toLowerCase().indexOf(dQuery) !== -1; });
        if (!dMatch) return false;
      }

      if (criteria.q) {
        var q = criteria.q.toLowerCase();
        var titleMatch = pkg.title.toLowerCase().indexOf(q) !== -1;
        var destMatch = pkg.destinations.some(function (d) { return d.toLowerCase().indexOf(q) !== -1; });
        var themeMatch = pkg.themes && pkg.themes.some(function (t) { return t.toLowerCase().indexOf(q) !== -1; });
        var sumMatch = pkg.summary && pkg.summary.toLowerCase().indexOf(q) !== -1;
        if (!titleMatch && !destMatch && !themeMatch && !sumMatch) return false;
      }

      if (criteria.dur && criteria.dur !== 'all') {
        var n = pkg.duration.nights;
        if (criteria.dur === 'up-to-3' && n > 3) return false;
        if (criteria.dur === '4-5' && (n < 4 || n > 5)) return false;
        if (criteria.dur === '6-7' && (n < 6 || n > 7)) return false;
        if (criteria.dur === '8+' && n < 8) return false;
      }

      // Budget check
      if (criteria.budgetPreset && criteria.budgetPreset !== 'all' && criteria.budgetPreset !== 'custom') {
        var p = pkg.startingPrice;
        if (criteria.budgetPreset === 'under-25k' && p >= 25000) return false;
        if (criteria.budgetPreset === '25k-50k' && (p < 25000 || p > 50000)) return false;
        if (criteria.budgetPreset === '50k-100k' && (p < 50000 || p > 100000)) return false;
        if (criteria.budgetPreset === '100k+' && p <= 100000) return false;
      } else {
        if (criteria.min && pkg.startingPrice < criteria.min) return false;
        if (criteria.max && pkg.startingPrice > criteria.max) return false;
      }

      // Themes check (OR within themes)
      if (criteria.themes && criteria.themes.length > 0) {
        var hasTheme = criteria.themes.some(function (t) {
          return pkg.themes && pkg.themes.indexOf(t) !== -1;
        });
        if (!hasTheme) return false;
      }

      // Hotel check (OR within hotel stars)
      if (criteria.hotels && criteria.hotels.length > 0) {
        var hasHotel = criteria.hotels.some(function (h) {
          return pkg.hotelStars === h;
        });
        if (!hasHotel) return false;
      }

      // Inclusions check (AND: must satisfy all selected inclusions)
      if (criteria.inclusions && criteria.inclusions.length > 0) {
        var hasAllInc = criteria.inclusions.every(function (incKey) {
          return pkg.inclusionFlags && pkg.inclusionFlags[incKey] === true;
        });
        if (!hasAllInc) return false;
      }

      return true;
    }

    $scope.getCurrentCriteria = function () {
      var themes = Object.keys($scope.selectedThemes).filter(function (t) { return $scope.selectedThemes[t]; });
      var hotels = Object.keys($scope.selectedHotels).filter(function (h) { return $scope.selectedHotels[h]; }).map(function (h) { return parseInt(h, 10); });
      var inclusions = Object.keys($scope.selectedInclusions).filter(function (i) { return $scope.selectedInclusions[i]; });
      return {
        type: $scope.typeFilter,
        q: $scope.searchQuery,
        dest: $scope.destinationFilter,
        dur: $scope.durationFilter,
        budgetPreset: $scope.budgetPreset,
        min: $scope.budgetMin,
        max: $scope.budgetMax,
        themes: themes,
        hotels: hotels,
        inclusions: inclusions
      };
    };

    // Filtered packages with sorting
    $scope.filteredPackages = function () {
      var criteria = $scope.getCurrentCriteria();
      var list = $scope.packages.filter(function (pkg) {
        return matchPackage(pkg, criteria);
      });

      return list.sort(function (a, b) {
        if ($scope.sortBy === 'price-asc') return a.startingPrice - b.startingPrice;
        if ($scope.sortBy === 'price-desc') return b.startingPrice - a.startingPrice;
        if ($scope.sortBy === 'dur-asc') return a.duration.nights - b.duration.nights;
        if ($scope.sortBy === 'dur-desc') return b.duration.nights - a.duration.nights;
        // Default: recommended (featured first, then price)
        if (a.featured !== b.featured) return b.featured ? 1 : -1;
        return a.startingPrice - b.startingPrice;
      });
    };

    // Counts for options
    $scope.getTypeCount = function (type) {
      if (type === 'all') return $scope.packages.length;
      return $scope.packages.filter(function (p) { return p.type === type; }).length;
    };

    $scope.getDurationCount = function (dur) {
      var crit = $scope.getCurrentCriteria();
      crit.dur = dur;
      return $scope.packages.filter(function (p) { return matchPackage(p, crit); }).length;
    };

    $scope.getBudgetPresetCount = function (preset) {
      var crit = $scope.getCurrentCriteria();
      crit.budgetPreset = preset;
      return $scope.packages.filter(function (p) { return matchPackage(p, crit); }).length;
    };

    $scope.getThemeCount = function (theme) {
      var crit = $scope.getCurrentCriteria();
      crit.themes = [theme];
      return $scope.packages.filter(function (p) { return matchPackage(p, crit); }).length;
    };

    $scope.getHotelCount = function (star) {
      var crit = $scope.getCurrentCriteria();
      crit.hotels = [star];
      return $scope.packages.filter(function (p) { return matchPackage(p, crit); }).length;
    };

    $scope.getInclusionCount = function (incKey) {
      var crit = $scope.getCurrentCriteria();
      crit.inclusions = [incKey];
      return $scope.packages.filter(function (p) { return matchPackage(p, crit); }).length;
    };

    // Active filter chips
    $scope.getActiveChips = function () {
      var chips = [];
      if ($scope.typeFilter && $scope.typeFilter !== 'all') {
        chips.push({
          type: 'type',
          label: $scope.typeFilter === 'domestic' ? 'Domestic' : 'International',
          remove: function () { $scope.typeFilter = 'all'; $scope.syncUrl(); }
        });
      }
      if ($scope.destinationFilter) {
        chips.push({
          type: 'dest',
          label: $scope.destinationFilter,
          remove: function () { $scope.destinationFilter = ''; $scope.syncUrl(); }
        });
      }
      if ($scope.searchQuery && $scope.searchQuery.trim()) {
        chips.push({
          type: 'q',
          label: '"' + $scope.searchQuery + '"',
          remove: function () { $scope.clearSearch(); }
        });
      }
      if ($scope.durationFilter && $scope.durationFilter !== 'all') {
        var durLabels = {
          'up-to-3': 'Up to 3 nights',
          '4-5': '4 to 5 nights',
          '6-7': '6 to 7 nights',
          '8+': '8+ nights'
        };
        chips.push({
          type: 'dur',
          label: durLabels[$scope.durationFilter] || $scope.durationFilter,
          remove: function () { $scope.durationFilter = 'all'; $scope.syncUrl(); }
        });
      }
      if ($scope.budgetPreset && $scope.budgetPreset !== 'all' && $scope.budgetPreset !== 'custom') {
        var budLabels = {
          'under-25k': 'Under ₹25,000',
          '25k-50k': '₹25,000 - ₹50,000',
          '50k-100k': '₹50,000 - ₹1,00,000',
          '100k+': '₹1,00,000+'
        };
        chips.push({
          type: 'budget',
          label: budLabels[$scope.budgetPreset] || $scope.budgetPreset,
          remove: function () { $scope.setBudgetPreset('all'); }
        });
      } else if ($scope.budgetPreset === 'custom' || ($scope.budgetMin > 10000 || $scope.budgetMax < 160000)) {
        chips.push({
          type: 'budget',
          label: '₹' + ($scope.budgetMin / 1000).toFixed(0) + 'k - ₹' + ($scope.budgetMax / 1000).toFixed(0) + 'k',
          remove: function () { $scope.setBudgetPreset('all'); }
        });
      }

      Object.keys($scope.selectedThemes).forEach(function (t) {
        if ($scope.selectedThemes[t]) {
          chips.push({
            type: 'theme',
            label: t,
            remove: function () { delete $scope.selectedThemes[t]; $scope.syncUrl(); }
          });
        }
      });

      Object.keys($scope.selectedHotels).forEach(function (h) {
        if ($scope.selectedHotels[h]) {
          chips.push({
            type: 'hotel',
            label: h + ' Star',
            remove: function () { delete $scope.selectedHotels[h]; $scope.syncUrl(); }
          });
        }
      });

      var incNames = {
        hotel: 'Hotel stay',
        meals: 'Meals',
        transfers: 'Transfers',
        sightseeing: 'Sightseeing',
        flights: 'Flights',
        visa: 'Visa assistance'
      };
      Object.keys($scope.selectedInclusions).forEach(function (i) {
        if ($scope.selectedInclusions[i]) {
          chips.push({
            type: 'inc',
            label: incNames[i] || i,
            remove: function () { delete $scope.selectedInclusions[i]; $scope.syncUrl(); }
          });
        }
      });

      return chips;
    };

    $scope.getActiveFiltersCount = function () {
      return $scope.getActiveChips().length;
    };

    // Dynamic suggested filter removal for empty states
    $scope.getSuggestedRemoval = function () {
      var chips = $scope.getActiveChips();
      if (chips.length === 0) return null;
      var best = null;
      var maxGained = 0;

      chips.forEach(function (chip) {
        var testCrit = angular.copy($scope.getCurrentCriteria());
        if (chip.type === 'type') testCrit.type = 'all';
        if (chip.type === 'dest') testCrit.dest = '';
        if (chip.type === 'q') testCrit.q = '';
        if (chip.type === 'dur') testCrit.dur = 'all';
        if (chip.type === 'budget') { testCrit.budgetPreset = 'all'; testCrit.min = 10000; testCrit.max = 160000; }
        if (chip.type === 'theme') { testCrit.themes = testCrit.themes.filter(function (t) { return t !== chip.label; }); }
        if (chip.type === 'hotel') { var star = parseInt(chip.label, 10); testCrit.hotels = testCrit.hotels.filter(function (h) { return h !== star; }); }
        if (chip.type === 'inc') { testCrit.inclusions = []; }

        var count = $scope.packages.filter(function (p) { return matchPackage(p, testCrit); }).length;
        if (count > maxGained) {
          maxGained = count;
          best = { chip: chip, count: count };
        }
      });

      return best;
    };

    // Route formatter: "2N Srinagar · 1N Gulmarg · 2N Pahalgam"
    $scope.formatRoute = function (pkg) {
      if (pkg.route && pkg.route.length > 0) {
        return pkg.route.map(function (r) {
          return r.nights + 'N ' + r.city;
        }).join(' · ');
      }
      return (pkg.destinations || []).join(' · ');
    };

    // Modal state for Enquire Now
    $scope.isModalOpen = false;
    $scope.modalPackage = null;

    $scope.openEnquiryModal = function (pkg) {
      $scope.modalPackage = pkg;
      $scope.isModalOpen = true;
      if ($window.document && $window.document.body) {
        $window.document.body.style.overflow = 'hidden';
      }
      $rootScope.$broadcast('preselectPackage', pkg);
    };

    $scope.closeEnquiryModal = function () {
      $scope.isModalOpen = false;
      $scope.modalPackage = null;
      if ($window.document && $window.document.body) {
        $window.document.body.style.overflow = '';
      }
    };

    // Listen to Esc key to close modal
    var keyHandler = function (e) {
      if (e.key === 'Escape' && $scope.isModalOpen) {
        $scope.$apply(function () {
          $scope.closeEnquiryModal();
        });
      }
    };
    angular.element($window).on('keydown', keyHandler);
    $scope.$on('$destroy', function () {
      angular.element($window).off('keydown', keyHandler);
      if ($window.document && $window.document.body) {
        $window.document.body.style.overflow = '';
      }
    });

    $scope.getSvgIllustration = function (key) {
      if ($scope.illustrations) {
        return $scope.illustrations.getSvg(key);
      }
      return '';
    };
  }]);\n\n  `;

content = content.slice(0, startIndex) + newTravelCtrl + content.slice(endIndex);
fs.writeFileSync(appJsPath, content, 'utf8');
console.log('Successfully updated TravelController in js/app.js');
