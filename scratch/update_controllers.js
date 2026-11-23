const fs = require('fs');

const appJsPath = 'js/app.js';
let content = fs.readFileSync(appJsPath, 'utf8');

// 1. Update RootController: add showModalNote and toggleModalNote
const resetTarget = `function resetModalForm() {
      $scope.modalForm = {
        firstName: '',
        lastName: '',
        mobile: '',
        email: '',
        city: '',
        travelMonth: '',
        travellers: 2,
        quantity: 1,
        message: '',
        consent: false,
        honeypot: ''
      };
      $scope.modalErrors = {};
      $scope.modalState = {
        isSubmitting: false,
        isSuccess: false,
        reference: '',
        errorMessage: ''
      };
    }`;

const resetReplacement = `function resetModalForm() {
      $scope.modalForm = {
        firstName: '',
        lastName: '',
        mobile: '',
        email: '',
        city: '',
        travelMonth: '',
        travellers: 2,
        quantity: 1,
        message: '',
        consent: false,
        honeypot: ''
      };
      $scope.showModalNote = false;
      $scope.modalErrors = {};
      $scope.modalState = {
        isSubmitting: false,
        isSuccess: false,
        reference: '',
        errorMessage: ''
      };
    }

    $scope.toggleModalNote = function ($event) {
      if ($event) $event.preventDefault();
      $scope.showModalNote = !$scope.showModalNote;
    };`;

if (content.includes(resetTarget)) {
  content = content.replace(resetTarget, resetReplacement);
  console.log('Updated resetModalForm in RootController');
} else {
  console.warn('resetTarget not found directly in RootController');
}

// Update openGiftCardModal to handle fitMode and 'other' brand fallback
const openGcTarget = `$scope.modalData = {
        id: card.id,
        slug: card.slug,
        name: card.name,
        category: card.category,
        image: card.image,
        logo: card.logo,
        amount: amount || (card.amounts ? card.amounts[0] : 1000)
      };`;

const openGcReplacement = `$scope.modalData = {
        id: card ? card.id : 'other',
        slug: card ? card.slug : 'other',
        name: card ? card.name : 'Other brand',
        category: card ? card.category : 'General',
        image: card ? card.image : null,
        fitMode: card ? (card.fitMode || (card.image ? 'cover' : 'placeholder')) : 'placeholder',
        logo: card ? card.logo : null,
        amount: amount || (card && card.amounts ? card.amounts[0] : 2000)
      };`;

if (content.includes(openGcTarget)) {
  content = content.replace(openGcTarget, openGcReplacement);
  console.log('Updated openGiftCardModal in RootController');
}

// 2. Replace TravelController, GiftCardsController, GiftCardDetailController
const controllersTarget = `  // Travel Packages Listing Controller (/travel) - Simplified
  app.controller('TravelController', ['$scope', '$rootScope', '$location', '$window', '$sce', function ($scope, $rootScope, $location, $window, $sce) {
    $window.scrollTo(0, 0);

    // Strip any query strings such as ?type=domestic or ?slug=...
    if (Object.keys($location.search() || {}).length > 0) {
      $location.search({});
    }

    var rawDestinations = ($window.LaviraData && $window.LaviraData.travelDestinations) || [];
    var illustrations = $window.LaviraData && $window.LaviraData.illustrations;

    $scope.destinations = rawDestinations.map(function (dest) {
      return {
        id: dest.id,
        name: dest.name,
        tagline: dest.tagline,
        packages: dest.packages.map(function (pkg) {
          var copy = angular.copy(pkg);
          if (illustrations && pkg.imageKey) {
            copy.trustedSvg = $sce.trustAsHtml(illustrations.getSvg(pkg.imageKey, pkg.accent || '#6D4FC9'));
          }
          return copy;
        })
      };
    });

    $scope.openEnquiryModal = function (pkg, $event) {
      $rootScope.$broadcast('openTravelModal', pkg, $event);
    };

    $scope.openOtherDestinationModal = function ($event) {
      $rootScope.$broadcast('openTravelModal', {
        id: 'other',
        title: 'Other destination',
        destination: 'Custom',
        duration: '',
        alt: 'Looking for another destination',
        imageKey: 'skyline',
        accent: '#6D4FC9'
      }, $event);
    };
  }]);

  // Gift Cards Listing Controller (/gift-cards) - Simplified
  app.controller('GiftCardsController', ['$scope', '$rootScope', '$location', '$window', function ($scope, $rootScope, $location, $window) {
    $window.scrollTo(0, 0);

    var allCards = ($window.LaviraData && $window.LaviraData.giftCards) || [];

    // Group into 4 categories in exact order: E-commerce, Travel, Food, Hot Deals
    var categoryOrder = ['E-commerce', 'Travel', 'Food', 'Hot Deals'];
    $scope.categories = categoryOrder.map(function (catTitle) {
      return {
        title: catTitle,
        cards: allCards.filter(function (c) {
          return c.category === catTitle;
        })
      };
    });
  }]);

  // Gift Card Detail Controller (/gift-cards/:slug)
  app.controller('GiftCardDetailController', ['$scope', '$rootScope', '$routeParams', '$location', '$window', function ($scope, $rootScope, $routeParams, $location, $window) {
    $window.scrollTo(0, 0);

    var slug = $routeParams.slug;
    var allCards = ($window.LaviraData && $window.LaviraData.giftCards) || [];
    var matchedCard = allCards.find(function (c) { return c.slug === slug || c.id === slug; });

    if (matchedCard) {
      $scope.card = matchedCard;
      $scope.selectedAmount = matchedCard.amounts && matchedCard.amounts.length > 0 ? matchedCard.amounts[0] : 1000;
      $window.document.title = matchedCard.name + ' Gift Card | Lavira';
    } else {
      $scope.card = null;
      $window.document.title = 'Gift Card Not Found | Lavira';
    }

    $scope.selectAmount = function (amt) {
      $scope.selectedAmount = amt;
    };

    $scope.openGiftCardModal = function (card, amt, $event) {
      $rootScope.$broadcast('openGiftCardModal', card, amt, $event);
    };
  }]);`;

const controllersReplacement = `  // ==========================================================================
  // REDESIGNED Travel Packages Controller (/travel)
  // Single-row category tabs, fixed-size horizontal cards, URL query sync (?destination=)
  // ==========================================================================
  app.controller('TravelController', ['$scope', '$rootScope', '$location', '$window', '$sce', '$timeout', function ($scope, $rootScope, $location, $window, $sce, $timeout) {
    $window.scrollTo(0, 0);

    var rawDestinations = ($window.LaviraData && $window.LaviraData.travelDestinations) || [];
    var rawPackages = ($window.LaviraData && $window.LaviraData.travelPackages) || [];
    var illustrations = $window.LaviraData && $window.LaviraData.illustrations;

    // Attach trusted SVG illustrations to packages
    var allPackages = rawPackages.map(function (pkg) {
      var copy = angular.copy(pkg);
      if (illustrations && pkg.imageKey) {
        copy.trustedSvg = $sce.trustAsHtml(illustrations.getSvg(pkg.imageKey, pkg.accent || '#6D4FC9'));
      }
      return copy;
    });

    // Build Tab Row: All (10) | Dubai (2) | Thailand (2) | Bali (2) | Kashmir (2) | Goa (2)
    var tabs = [{ id: 'all', name: 'All', count: allPackages.length }];
    rawDestinations.forEach(function (d) {
      var dCount = allPackages.filter(function (p) {
        return p.destination.toLowerCase() === d.name.toLowerCase();
      }).length;
      tabs.push({ id: d.id, name: d.name, count: dCount, tagline: d.tagline });
    });
    $scope.destinationTabs = tabs;

    // Sync active tab with URL query parameter ?destination=
    function syncFromUrl() {
      var searchParams = $location.search() || {};
      var destParam = (searchParams.destination || 'all').toLowerCase();
      var validIds = tabs.map(function (t) { return t.id; });
      if (validIds.indexOf(destParam) === -1) {
        destParam = 'all';
      }
      $scope.activeTab = destParam;
      updateVisiblePackages();
    }

    function updateVisiblePackages() {
      if ($scope.activeTab === 'all') {
        $scope.visiblePackages = allPackages;
        $scope.activeDestination = null;
      } else {
        var foundDest = tabs.find(function (t) { return t.id === $scope.activeTab; });
        $scope.activeDestination = foundDest || null;
        $scope.visiblePackages = allPackages.filter(function (p) {
          return p.destination.toLowerCase() === (foundDest ? foundDest.name.toLowerCase() : '');
        });
      }
    }

    syncFromUrl();

    // Select Tab handler
    $scope.selectTab = function (tabId) {
      if ($scope.activeTab === tabId) return;
      $scope.activeTab = tabId;
      if (tabId === 'all') {
        $location.search('destination', null);
      } else {
        $location.search('destination', tabId);
      }
      updateVisiblePackages();
    };

    // Keyboard navigation (Arrow keys between tabs)
    $scope.onTabKeydown = function ($event, index) {
      var key = $event.key;
      var newIndex = -1;
      if (key === 'ArrowRight' || key === 'ArrowDown') {
        newIndex = (index + 1) % tabs.length;
      } else if (key === 'ArrowLeft' || key === 'ArrowUp') {
        newIndex = (index - 1 + tabs.length) % tabs.length;
      }
      if (newIndex >= 0) {
        $event.preventDefault();
        var nextTab = tabs[newIndex];
        $scope.selectTab(nextTab.id);
        $timeout(function () {
          var btn = document.getElementById('tab-dest-' + nextTab.id);
          if (btn) btn.focus();
        }, 50);
      }
    };

    // Watch for back/forward browser navigation
    $scope.$on('$locationChangeSuccess', function () {
      syncFromUrl();
    });

    $scope.openEnquiryModal = function (pkg, $event) {
      $rootScope.$broadcast('openTravelModal', pkg, $event);
    };

    $scope.openOtherDestinationModal = function ($event) {
      $rootScope.$broadcast('openTravelModal', {
        id: 'other',
        title: 'Other destination',
        destination: 'Custom',
        duration: '',
        alt: 'Looking for another destination',
        imageKey: 'skyline',
        accent: '#6D4FC9'
      }, $event);
    };
  }]);

  // ==========================================================================
  // REDESIGNED Gift Cards Listing Controller (/gift-cards)
  // Single-row category tabs, GiftCardImage, 5/4/3/2 grid, URL sync (?category=)
  // ==========================================================================
  app.controller('GiftCardsController', ['$scope', '$rootScope', '$location', '$window', '$timeout', function ($scope, $rootScope, $location, $window, $timeout) {
    $window.scrollTo(0, 0);

    var allCards = ($window.LaviraData && $window.LaviraData.giftCards) || [];
    var categories = ($window.LaviraData && $window.LaviraData.giftCards && $window.LaviraData.giftCards.categories) || [
      { id: 'e-commerce', slug: 'e-commerce', title: 'E-commerce' },
      { id: 'travel', slug: 'travel', title: 'Travel' },
      { id: 'food', slug: 'food', title: 'Food' },
      { id: 'hot-deals', slug: 'hot-deals', title: 'Hot Deals' }
    ];

    // Build Tab Row: All (10) | E-commerce (4) | Travel (3) | Food (1) | Hot Deals (2)
    var tabs = [{ slug: 'all', title: 'All', count: allCards.length }];
    categories.forEach(function (cat) {
      var count = allCards.filter(function (c) {
        return c.categorySlug === cat.slug || c.category.toLowerCase() === cat.title.toLowerCase();
      }).length;
      tabs.push({ slug: cat.slug, title: cat.title, count: count });
    });
    $scope.categoryTabs = tabs;

    // Sync active category with URL query parameter ?category=
    function syncFromUrl() {
      var searchParams = $location.search() || {};
      var catParam = (searchParams.category || 'all').toLowerCase();
      var validSlugs = tabs.map(function (t) { return t.slug; });
      if (validSlugs.indexOf(catParam) === -1) {
        catParam = 'all';
      }
      $scope.activeCategory = catParam;
      updateVisibleCards();
    }

    function updateVisibleCards() {
      if ($scope.activeCategory === 'all') {
        $scope.visibleCards = allCards;
        $scope.currentCategoryObj = null;
      } else {
        var foundCat = tabs.find(function (t) { return t.slug === $scope.activeCategory; });
        $scope.currentCategoryObj = foundCat || null;
        $scope.visibleCards = allCards.filter(function (c) {
          return c.categorySlug === $scope.activeCategory || c.category.toLowerCase() === (foundCat ? foundCat.title.toLowerCase() : '');
        });
      }
    }

    syncFromUrl();

    // Select category handler
    $scope.selectCategory = function (catSlug) {
      if ($scope.activeCategory === catSlug) return;
      $scope.activeCategory = catSlug;
      if (catSlug === 'all') {
        $location.search('category', null);
      } else {
        $location.search('category', catSlug);
      }
      updateVisibleCards();
    };

    // Keyboard navigation (Arrow keys between tabs)
    $scope.onTabKeydown = function ($event, index) {
      var key = $event.key;
      var newIndex = -1;
      if (key === 'ArrowRight' || key === 'ArrowDown') {
        newIndex = (index + 1) % tabs.length;
      } else if (key === 'ArrowLeft' || key === 'ArrowUp') {
        newIndex = (index - 1 + tabs.length) % tabs.length;
      }
      if (newIndex >= 0) {
        $event.preventDefault();
        var nextTab = tabs[newIndex];
        $scope.selectCategory(nextTab.slug);
        $timeout(function () {
          var btn = document.getElementById('tab-cat-' + nextTab.slug);
          if (btn) btn.focus();
        }, 50);
      }
    };

    // Watch for back/forward browser navigation
    $scope.$on('$locationChangeSuccess', function () {
      syncFromUrl();
    });

    // Modal for extra dashed tile ("Need another brand?")
    $scope.openOtherBrandModal = function ($event) {
      $rootScope.$broadcast('openGiftCardModal', {
        id: 'other-brand',
        slug: 'other',
        name: 'Other brand',
        category: 'Gift card',
        fitMode: 'placeholder',
        image: null,
        logo: null,
        amounts: [2000]
      }, 2000, $event);
    };
  }]);

  // ==========================================================================
  // REDESIGNED Gift Card Detail Controller (/gift-cards/:slug)
  // Centered balanced 2-column layout, amount chips radio group, more in category
  // ==========================================================================
  app.controller('GiftCardDetailController', ['$scope', '$rootScope', '$routeParams', '$location', '$window', '$timeout', function ($scope, $rootScope, $routeParams, $location, $window, $timeout) {
    $window.scrollTo(0, 0);

    var slug = $routeParams.slug;
    var allCards = ($window.LaviraData && $window.LaviraData.giftCards) || [];
    var matchedCard = allCards.find(function (c) { return c.slug === slug || c.id === slug; });

    if (matchedCard) {
      $scope.notFound = false;
      $scope.giftCard = matchedCard;
      $scope.amounts = matchedCard.amounts || [1000, 2000, 5000, 10000];
      $scope.selectedAmount = $scope.amounts[0] || 1000;
      $window.document.title = matchedCard.name + ' Gift Card | Lavira';

      // Calculate "More in Category" (other cards from same category, or from All if none)
      var sameCatCards = allCards.filter(function (c) {
        return c.slug !== matchedCard.slug && c.category === matchedCard.category;
      });
      if (sameCatCards.length === 0) {
        sameCatCards = allCards.filter(function (c) { return c.slug !== matchedCard.slug; }).slice(0, 5);
      }
      $scope.moreCards = sameCatCards.slice(0, 5);
    } else {
      $scope.notFound = true;
      $scope.giftCard = null;
      $window.document.title = 'Gift Card Not Found | Lavira';
    }

    $scope.selectAmount = function (amt) {
      $scope.selectedAmount = amt;
    };

    // Keyboard navigation for amount chips (Arrow keys + space/enter)
    $scope.onChipKeydown = function ($event, index) {
      var key = $event.key;
      var newIndex = -1;
      if (key === 'ArrowRight' || key === 'ArrowDown') {
        newIndex = (index + 1) % $scope.amounts.length;
      } else if (key === 'ArrowLeft' || key === 'ArrowUp') {
        newIndex = (index - 1 + $scope.amounts.length) % $scope.amounts.length;
      }
      if (newIndex >= 0) {
        $event.preventDefault();
        $scope.selectedAmount = $scope.amounts[newIndex];
      }
    };

    $scope.openCardModal = function ($event) {
      if ($scope.giftCard) {
        $rootScope.$broadcast('openGiftCardModal', $scope.giftCard, $scope.selectedAmount, $event);
      }
    };
  }]);`;

const s = content.lastIndexOf("app.controller('TravelController'");
const e = content.indexOf("app.controller('PartnerTickerController'");

if (s !== -1 && e !== -1) {
  // Find preceding comment if any
  const commentStart = content.lastIndexOf('//', s);
  const replaceStart = (commentStart !== -1 && (s - commentStart < 120)) ? commentStart : s;
  content = content.slice(0, replaceStart) + controllersReplacement + '\n\n  ' + content.slice(e);
  console.log('Successfully replaced Travel, GiftCards, and Detail controllers by index slice');
} else {
  console.error('Could not find slice boundaries in js/app.js: s=' + s + ', e=' + e);
}

fs.writeFileSync(appJsPath, content, 'utf8');
console.log('Finished updating js/app.js');
