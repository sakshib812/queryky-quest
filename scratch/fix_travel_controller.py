with open('js/app.js', 'r', encoding='utf-8') as f:
    code = f.read()

start_marker = "  // ==========================================================================\n  // REDESIGNED Travel Packages Controller (/travel)\n  // Single-row category tabs, fixed-size horizontal cards, URL query sync (?destination=)\n  // ==========================================================================\n  app.controller('TravelController',"
end_marker = "  // ==========================================================================\n  // GIFT CARDS LISTING CONTROLLER (/gift-cards)"

s_idx = code.find(start_marker)
e_idx = code.find(end_marker)

if s_idx == -1 or e_idx == -1:
    print(f"Error finding markers: s_idx={s_idx}, e_idx={e_idx}")
    exit(1)

new_travel_controller = """  // ==========================================================================
  // TRAVEL PACKAGES CONTROLLER (/travel)
  // Minimal text tabs, sliding underline, image-led cards (4:3), URL sync (?destination=)
  // ==========================================================================
  app.controller('TravelController', ['$scope', '$rootScope', '$location', '$window', '$timeout', function ($scope, $rootScope, $location, $window, $timeout) {
    $window.scrollTo(0, 0);

    var rawDestinations = ($window.LaviraData && $window.LaviraData.travelDestinations) || [];
    var allPackages = ($window.LaviraData && $window.LaviraData.travelPackages) || [];

    // Travel tabs: All | Dubai | Thailand | Bali | Kashmir | Goa (NO COUNTS!)
    var tabs = [{ id: 'all', name: 'All' }];
    rawDestinations.forEach(function (d) {
      tabs.push({ id: d.id, name: d.name, tagline: d.tagline });
    });
    $scope.destinationTabs = tabs;

    function syncIndicator(retries) {
      if (typeof retries === 'undefined') retries = 8;
      $timeout(function () {
        var btn = document.getElementById('tab-dest-' + $scope.activeTab);
        var tablist = btn ? btn.closest('.minimal-tablist') : null;
        var indicator = tablist ? tablist.querySelector('.minimal-tab-indicator') : null;
        if (btn && indicator && btn.offsetWidth > 0) {
          indicator.style.left = btn.offsetLeft + 'px';
          indicator.style.width = btn.offsetWidth + 'px';
          if (typeof btn.scrollIntoView === 'function') {
            btn.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
          }
        } else if (retries > 0) {
          syncIndicator(retries - 1);
        }
      }, 50);
    }

    function syncFromUrl() {
      var searchParams = $location.search() || {};
      var destParam = (searchParams.destination || 'all').toLowerCase();
      var validIds = tabs.map(function (t) { return t.id; });
      if (validIds.indexOf(destParam) === -1) {
        destParam = 'all';
      }
      $scope.activeTab = destParam;
      updateVisiblePackages();
      syncIndicator();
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

    $scope.selectTab = function (tabId) {
      if ($scope.activeTab === tabId) return;
      $scope.activeTab = tabId;
      if (tabId === 'all') {
        $location.search('destination', null);
      } else {
        $location.search('destination', tabId);
      }
      updateVisiblePackages();
      syncIndicator();
    };

    $scope.onTabKeydown = function ($event, index) {
      var key = $event.key;
      var newIndex = -1;
      if (key === 'ArrowRight' || key === 'ArrowDown') {
        newIndex = (index + 1) % tabs.length;
      } else if (key === 'ArrowLeft' || key === 'ArrowUp') {
        newIndex = (index - 1 + tabs.length) % tabs.length;
      } else if (key === 'Home') {
        newIndex = 0;
      } else if (key === 'End') {
        newIndex = tabs.length - 1;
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

    angular.element($window).on('resize', syncIndicator);
    $scope.$on('$destroy', function () {
      angular.element($window).off('resize', syncIndicator);
    });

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
        image: null
      }, $event);
    };
  }]);\n\n"""

code = code[:s_idx] + new_travel_controller + code[e_idx:]

with open('js/app.js', 'w', encoding='utf-8') as f:
    f.write(code)

print("Successfully replaced TravelController in js/app.js")

