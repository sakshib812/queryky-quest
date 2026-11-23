with open('js/app.js', 'r', encoding='utf-8') as f:
    js_code = f.read()

# 1. Update performScroll
old_perform_scroll = '''    function performScroll(targetId) {
      if (targetId === 'hero' || targetId === 'hero-contact-card' || targetId === 'contact') {
        var el = document.getElementById('hero') || document.getElementById('hero-contact-card') || document.getElementById('contact');
        if (el) {
          el.scrollIntoView({ behavior: 'smooth', block: 'start' });
          var input = el.querySelector('input');
          if (input) {
            $timeout(function () { input.focus(); }, 400);
          }
        }
        return;
      }'''

new_perform_scroll = '''    function performScroll(targetId) {
      if (targetId === 'hero') {
        var el = document.getElementById('hero');
        if (el) {
          el.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
        return;
      }
      if (targetId === 'contact' || targetId === 'hero-contact-card') {
        var el = document.getElementById('contact') || document.getElementById('hero-contact-card');
        if (el) {
          var headerOffset = 64;
          var elementPosition = el.getBoundingClientRect().top + ($window.pageYOffset || 0);
          var offsetPosition = elementPosition - headerOffset;
          $window.scrollTo({
            top: offsetPosition,
            behavior: 'smooth'
          });
          var card = document.getElementById('hero-contact-card') || el.querySelector('.hero-contact-card') || el;
          if (card) {
            card.classList.remove('form-glow-pulse', 'glow-pulse');
            void card.offsetWidth;
            card.classList.add('glow-pulse');
            var input = card.querySelector('input:not([type=hidden])');
            if (input) {
              $timeout(function () { input.focus(); }, 400);
            }
          }
        }
        return;
      }'''

if old_perform_scroll in js_code:
    js_code = js_code.replace(old_perform_scroll, new_perform_scroll)
    print("Updated performScroll")
else:
    print("WARNING: old_perform_scroll not found")

# 2. Update onServiceClick
old_service_click = '''    $scope.onServiceClick = function (service, $event) {
      if (service.link) {
        $location.path(service.link.replace('#', ''));
        return;
      }
      if ($event) $event.preventDefault();
      $rootScope.$broadcast('selectServiceInterest', service.interest);
      var contactEl = document.getElementById('hero-contact-card') || document.getElementById('contact');
      if (contactEl) {
        contactEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
        contactEl.classList.remove('form-glow-pulse');
        void contactEl.offsetWidth;
        contactEl.classList.add('form-glow-pulse');
      }
    };'''

new_service_click = '''    $scope.onServiceClick = function (service, $event) {
      if (service.link) {
        $location.path(service.link.replace('#', ''));
        return;
      }
      if ($event) $event.preventDefault();
      $rootScope.$broadcast('selectServiceInterest', service.interest);
      var contactEl = document.getElementById('contact') || document.getElementById('hero-contact-card');
      if (contactEl) {
        var headerOffset = 64;
        var elementPosition = contactEl.getBoundingClientRect().top + ($window.pageYOffset || 0);
        var offsetPosition = elementPosition - headerOffset;
        $window.scrollTo({
          top: offsetPosition,
          behavior: 'smooth'
        });
        var card = document.getElementById('hero-contact-card') || contactEl.querySelector('.hero-contact-card') || contactEl;
        if (card) {
          card.classList.remove('form-glow-pulse', 'glow-pulse');
          void card.offsetWidth;
          card.classList.add('glow-pulse');
        }
      }
    };'''

if old_service_click in js_code:
    js_code = js_code.replace(old_service_click, new_service_click)
    print("Updated onServiceClick")
else:
    print("WARNING: old_service_click not found")

# 3. Update applyForRole
old_apply_for_role = '''    $scope.applyForRole = function (interestValue, $event) {
      if ($event) $event.preventDefault();
      $rootScope.$broadcast('prefillEnquiryInterest', interestValue || 'Become a Partner');
      var el = document.getElementById('contact');
      if (el) {
        el.scrollIntoView({ behavior: 'smooth' });
      }
    };'''

new_apply_for_role = '''    $scope.applyForRole = function (interestValue, $event) {
      if ($event) $event.preventDefault();
      $rootScope.$broadcast('selectServiceInterest', interestValue || 'Become a Partner');
      $rootScope.$broadcast('prefillEnquiryInterest', interestValue || 'Become a Partner');
      var contactEl = document.getElementById('contact') || document.getElementById('hero-contact-card');
      if (contactEl) {
        var headerOffset = 64;
        var elementPosition = contactEl.getBoundingClientRect().top + (window.pageYOffset || 0);
        var offsetPosition = elementPosition - headerOffset;
        window.scrollTo({
          top: offsetPosition,
          behavior: 'smooth'
        });
        var card = document.getElementById('hero-contact-card') || contactEl.querySelector('.hero-contact-card') || contactEl;
        if (card) {
          card.classList.remove('form-glow-pulse', 'glow-pulse');
          void card.offsetWidth;
          card.classList.add('glow-pulse');
        }
      }
    };'''

if old_apply_for_role in js_code:
    js_code = js_code.replace(old_apply_for_role, new_apply_for_role)
    print("Updated applyForRole")
else:
    print("WARNING: old_apply_for_role not found")

# 4. Update checkUrlPreselection in HeroContactController
old_check_url = '''    function checkUrlPreselection() {
      var query = $location.search() || {};
      if (query.service === 'travel' || query.package) {
        $scope.formData.interestedIn = 'Travel packages';
        if (query.package) {
          var matchedPkg = $scope.packagesList.find(function (p) { return p.slug === query.package || p.id === query.package; });
          if (matchedPkg) {
            $scope.formData.packageTitle = matchedPkg.title;
          } else {
            $scope.formData.packageTitle = 'Other destination';
          }
        }
      } else if (query.service === 'gift-card' || query.card) {
        $scope.formData.interestedIn = 'Gift cards';
        if (query.card) {
          var matchedCard = $scope.giftCardsList.find(function (c) { return c.id === query.card || c.slug === query.card; });
          if (matchedCard) {
            $scope.formData.giftCardName = matchedCard.name;
          }
        }
      }
    }'''

new_check_url = '''    function checkUrlPreselection() {
      var query = $location.search() || {};
      if (query.role) {
        if (query.role === 'retailer') $scope.formData.interestedIn = 'Become a Retailer / Agent';
        else if (query.role === 'distributor') $scope.formData.interestedIn = 'Become a Distributor';
        else if (query.role === 'master-distributor') $scope.formData.interestedIn = 'Become a Master Distributor';
        else if (query.role === 'whitelabel') $scope.formData.interestedIn = 'Whitelabel partnership';
        else $scope.formData.interestedIn = query.role;
      } else if (query.service === 'travel' || query.package) {
        $scope.formData.interestedIn = 'Travel packages';
        if (query.package) {
          var matchedPkg = $scope.packagesList.find(function (p) { return p.slug === query.package || p.id === query.package; });
          if (matchedPkg) {
            $scope.formData.packageTitle = matchedPkg.title;
          } else {
            $scope.formData.packageTitle = 'Other destination';
          }
        }
      } else if (query.service === 'gift-card' || query.card) {
        $scope.formData.interestedIn = 'Gift cards';
        if (query.card) {
          var matchedCard = $scope.giftCardsList.find(function (c) { return c.id === query.card || c.slug === query.card; });
          if (matchedCard) {
            $scope.formData.giftCardName = matchedCard.name;
          }
        }
      } else if (query.service) {
        $scope.formData.interestedIn = query.service;
      }
    }'''

if old_check_url in js_code:
    js_code = js_code.replace(old_check_url, new_check_url)
    print("Updated checkUrlPreselection")
else:
    print("WARNING: old_check_url not found")

# Also ensure prefillEnquiryInterest is handled in HeroContactController
old_broadcast_listener = '''    $rootScope.$on('selectServiceInterest', function (event, interest) {
      $scope.$applyAsync(function () {
        if (interest === 'Travel Packages' || interest === 'travel') {
          $scope.formData.interestedIn = 'Travel packages';
        } else if (interest === 'Gift Cards' || interest === 'gift-card') {
          $scope.formData.interestedIn = 'Gift cards';
        } else {
          $scope.formData.interestedIn = interest;
        }
      });
    });'''

new_broadcast_listener = '''    $rootScope.$on('selectServiceInterest', function (event, interest) {
      $scope.$applyAsync(function () {
        if (interest === 'Travel Packages' || interest === 'travel') {
          $scope.formData.interestedIn = 'Travel packages';
        } else if (interest === 'Gift Cards' || interest === 'gift-card') {
          $scope.formData.interestedIn = 'Gift cards';
        } else {
          $scope.formData.interestedIn = interest;
        }
      });
    });

    $rootScope.$on('prefillEnquiryInterest', function (event, interest) {
      $scope.$applyAsync(function () {
        $scope.formData.interestedIn = interest;
      });
    });'''

if old_broadcast_listener in js_code:
    js_code = js_code.replace(old_broadcast_listener, new_broadcast_listener)
    print("Updated broadcast listeners in HeroContactController")
else:
    print("WARNING: old_broadcast_listener not found")

# 5. Add HeroVisualController to js/app.js
hero_visual_controller_code = '''
  // =========================================================================
  // HERO VISUAL CONTROLLER (Hand-Crafted Animated Illustration)
  // 3.2s Auto-Cycle across 4 services, hover pause/switch, desktop parallax,
  // IntersectionObserver & visibility pause, reduced motion static composition
  // =========================================================================
  app.controller('HeroVisualController', ['$scope', '$interval', '$element', function ($scope, $interval, $element) {
    var services = ['recharge', 'bills', 'travel', 'gift'];
    $scope.activeService = 'recharge';
    $scope.isHovered = false;
    var timer = null;
    var isVisible = true;

    function startCycle() {
      stopCycle();
      timer = $interval(function () {
        if (!$scope.isHovered && isVisible && !document.hidden) {
          var currentIdx = services.indexOf($scope.activeService);
          var nextIdx = (currentIdx + 1) % services.length;
          $scope.activeService = services[nextIdx];
        }
      }, 3200);
    }

    function stopCycle() {
      if (timer) {
        $interval.cancel(timer);
        timer = null;
      }
    }

    $scope.onTileHover = function (serviceName) {
      $scope.isHovered = true;
      $scope.activeService = serviceName;
    };

    $scope.onTileLeave = function () {
      $scope.isHovered = false;
    };

    startCycle();

    var el = $element[0];

    // IntersectionObserver to pause when offscreen
    var observer;
    if ('IntersectionObserver' in window) {
      observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          isVisible = entry.isIntersecting;
          if (isVisible && !document.hidden) {
            el.classList.remove('hv-paused');
          } else {
            el.classList.add('hv-paused');
          }
        });
      }, { threshold: 0.1 });
      observer.observe(el);
    }

    // Visibility change listener
    function onVisibilityChange() {
      if (document.hidden) {
        el.classList.add('hv-paused');
      } else if (isVisible) {
        el.classList.remove('hv-paused');
      }
    }
    document.addEventListener('visibilitychange', onVisibilityChange);

    // Desktop Mouse Parallax (>=992px & hover: hover)
    var parallaxCleanup = null;
    if (window.innerWidth >= 992 && window.matchMedia && window.matchMedia('(hover: hover)').matches) {
      var heroSection = el.closest('.hero-section') || el;
      var phoneGroup = el.querySelector('.hv-phone-group');
      var tilesGroup = el.querySelector('.hv-tiles-group');
      var orbitGroup = el.querySelector('.hv-orbit-group');

      function onMouseMove(e) {
        if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
        var rect = heroSection.getBoundingClientRect();
        var cx = rect.left + rect.width / 2;
        var cy = rect.top + rect.height / 2;
        var dx = (e.clientX - cx) / (rect.width / 2);
        var dy = (e.clientY - cy) / (rect.height / 2);

        // Subtle tilt: phone 4px, tiles 8px, orbit 12px
        if (phoneGroup) phoneGroup.style.transform = 'translate(' + (dx * 4).toFixed(1) + 'px, ' + (dy * 4).toFixed(1) + 'px)';
        if (tilesGroup) tilesGroup.style.transform = 'translate(' + (dx * 8).toFixed(1) + 'px, ' + (dy * 8).toFixed(1) + 'px)';
        if (orbitGroup) orbitGroup.style.transform = 'translate(' + (dx * 12).toFixed(1) + 'px, ' + (dy * 12).toFixed(1) + 'px)';
      }

      function onMouseLeave() {
        if (phoneGroup) phoneGroup.style.transform = '';
        if (tilesGroup) tilesGroup.style.transform = '';
        if (orbitGroup) orbitGroup.style.transform = '';
      }

      heroSection.addEventListener('mousemove', onMouseMove);
      heroSection.addEventListener('mouseleave', onMouseLeave);

      parallaxCleanup = function () {
        heroSection.removeEventListener('mousemove', onMouseMove);
        heroSection.removeEventListener('mouseleave', onMouseLeave);
      };
    }

    $scope.$on('$destroy', function () {
      stopCycle();
      if (observer) observer.disconnect();
      document.removeEventListener('visibilitychange', onVisibilityChange);
      if (parallaxCleanup) parallaxCleanup();
    });
  }]);
'''

# Append HeroVisualController before the closing of the app
js_code += hero_visual_controller_code

with open('js/app.js', 'w', encoding='utf-8') as f:
    f.write(js_code)

print("Updated js/app.js successfully!")
