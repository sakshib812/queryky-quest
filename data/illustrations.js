/**
 * Lavira - Minimal Travel SVG Illustrations
 * 16:10 aspect ratio vectors styled in brand lavender palette with distinct mood accents
 */

(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.LaviraData = root.LaviraData || {};
    root.LaviraData.illustrations = factory();
  }
}(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var svgs = {
    hills: function (accentColor) {
      accentColor = accentColor || '#6D4FC9';
      return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 250" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">' +
        '<defs>' +
          '<linearGradient id="hillsSky" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#EFEAFD"/>' +
            '<stop offset="100%" stop-color="#DDD3FA"/>' +
          '</linearGradient>' +
          '<linearGradient id="hill1" x1="0" y1="0" x2="1" y2="1">' +
            '<stop offset="0%" stop-color="#5336A8"/>' +
            '<stop offset="100%" stop-color="#3F2A7E"/>' +
          '</linearGradient>' +
          '<linearGradient id="hill2" x1="0" y1="0" x2="1" y2="1">' +
            '<stop offset="0%" stop-color="#8A6FE0"/>' +
            '<stop offset="100%" stop-color="#6D4FC9"/>' +
          '</linearGradient>' +
          '<linearGradient id="hill3" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#C4B5F5"/>' +
            '<stop offset="100%" stop-color="#A890EE"/>' +
          '</linearGradient>' +
        '</defs>' +
        '<rect width="400" height="250" fill="url(#hillsSky)"/>' +
        '<circle cx="310" cy="70" r="32" fill="#FFFFFF" opacity="0.8"/>' +
        '<path d="M60 250 L160 110 L260 250 Z" fill="url(#hill3)" opacity="0.85"/>' +
        '<path d="M190 250 L290 85 L390 250 Z" fill="url(#hill3)" opacity="0.6"/>' +
        '<path d="M-40 250 L90 130 L220 250 Z" fill="url(#hill2)" opacity="0.9"/>' +
        '<path d="M130 250 L270 145 L410 250 Z" fill="url(#hill2)" opacity="0.95"/>' +
        '<path d="M50 250 L180 160 L320 250 Z" fill="url(#hill1)"/>' +
        '<path d="M-20 250 Q120 180 250 250 Z" fill="#2B1B54" opacity="0.95"/>' +
        '<path d="M160 110 L145 130 Q160 125 175 130 Z" fill="#FFFFFF" opacity="0.9"/>' +
        '<path d="M290 85 L272 108 Q290 102 308 108 Z" fill="#FFFFFF" opacity="0.9"/>' +
        '<g fill="#3F2A7E" opacity="0.7">' +
          '<polygon points="40,240 46,215 52,240"/>' +
          '<polygon points="65,245 72,210 79,245"/>' +
          '<polygon points="95,248 100,225 105,248"/>' +
          '<polygon points="340,245 348,205 356,245"/>' +
        '</g>' +
      '</svg>';
    },

    beach: function (accentColor) {
      accentColor = accentColor || '#8A6FE0';
      return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 250" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">' +
        '<defs>' +
          '<linearGradient id="beachSky" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#DDD3FA"/>' +
            '<stop offset="60%" stop-color="#F8F6FF"/>' +
            '<stop offset="100%" stop-color="#FCD6D4"/>' +
          '</linearGradient>' +
          '<linearGradient id="seaGrad" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#6D4FC9"/>' +
            '<stop offset="40%" stop-color="#5336A8"/>' +
            '<stop offset="100%" stop-color="#3F2A7E"/>' +
          '</linearGradient>' +
          '<linearGradient id="sandGrad" x1="0" y1="0" x2="1" y2="1">' +
            '<stop offset="0%" stop-color="#DDD3FA"/>' +
            '<stop offset="100%" stop-color="#C4B5F5"/>' +
          '</linearGradient>' +
        '</defs>' +
        '<rect width="400" height="250" fill="url(#beachSky)"/>' +
        '<circle cx="200" cy="130" r="44" fill="#FFFFFF" opacity="0.85"/>' +
        '<rect x="0" y="140" width="400" height="70" fill="url(#seaGrad)" opacity="0.85"/>' +
        '<path d="M0 160 Q100 155 200 160 T400 160 L400 250 L0 250 Z" fill="url(#sandGrad)"/>' +
        '<path d="M0 195 Q150 175 400 190 L400 250 L0 250 Z" fill="#EFEAFD"/>' +
        '<path d="M340 250 Q310 180 320 120" stroke="#5336A8" stroke-width="7" stroke-linecap="round" fill="none"/>' +
        '<path d="M320 120 Q280 110 260 135" stroke="#5336A8" stroke-width="4" fill="none"/>' +
        '<path d="M320 120 Q300 90 280 95" stroke="#6D4FC9" stroke-width="4" fill="none"/>' +
        '<path d="M320 120 Q350 85 370 95" stroke="#6D4FC9" stroke-width="4" fill="none"/>' +
        '<path d="M320 120 Q365 110 375 130" stroke="#5336A8" stroke-width="4" fill="none"/>' +
        '<path d="M50 148 Q65 142 80 148 Q95 142 110 148" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.6"/>' +
      '</svg>';
    },

    skyline: function (accentColor) {
      accentColor = accentColor || '#6D4FC9';
      return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 250" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">' +
        '<defs>' +
          '<linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#2B1B54"/>' +
            '<stop offset="70%" stop-color="#5336A8"/>' +
            '<stop offset="100%" stop-color="#8A6FE0"/>' +
          '</linearGradient>' +
          '<linearGradient id="bldgGrad" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#3F2A7E"/>' +
            '<stop offset="100%" stop-color="#2B1B54"/>' +
          '</linearGradient>' +
        '</defs>' +
        '<rect width="400" height="250" fill="url(#skyGrad)"/>' +
        '<circle cx="80" cy="70" r="26" fill="#DDD3FA" opacity="0.6"/>' +
        '<rect x="30" y="110" width="35" height="140" fill="#3F2A7E" opacity="0.5"/>' +
        '<rect x="90" y="80" width="45" height="170" fill="#3F2A7E" opacity="0.6"/>' +
        '<polygon points="112,40 110,80 115,80" fill="#DDD3FA"/>' +
        '<rect x="160" y="120" width="40" height="130" fill="#5336A8" opacity="0.7"/>' +
        '<rect x="220" y="60" width="50" height="190" fill="#3F2A7E" opacity="0.8"/>' +
        '<polygon points="245,25 243,60 247,60" fill="#DDD3FA"/>' +
        '<rect x="290" y="105" width="45" height="145" fill="#5336A8" opacity="0.7"/>' +
        '<rect x="350" y="130" width="35" height="120" fill="#3F2A7E" opacity="0.6"/>' +
        '<rect x="0" y="215" width="400" height="35" fill="#2B1B54"/>' +
        '<g fill="#DDD3FA" opacity="0.7">' +
          '<rect x="230" y="75" width="6" height="6"/><rect x="245" y="75" width="6" height="6"/>' +
          '<rect x="230" y="95" width="6" height="6"/><rect x="245" y="95" width="6" height="6"/>' +
          '<rect x="230" y="115" width="6" height="6"/><rect x="245" y="115" width="6" height="6"/>' +
          '<rect x="100" y="95" width="6" height="6"/><rect x="115" y="95" width="6" height="6"/>' +
          '<rect x="100" y="115" width="6" height="6"/><rect x="115" y="115" width="6" height="6"/>' +
          '<rect x="300" y="120" width="6" height="6"/><rect x="315" y="120" width="6" height="6"/>' +
        '</g>' +
      '</svg>';
    },

    desert: function (accentColor) {
      return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 250" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">' +
        '<defs>' +
          '<linearGradient id="desertSky" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#5336A8"/>' +
            '<stop offset="60%" stop-color="#8A6FE0"/>' +
            '<stop offset="100%" stop-color="#DDD3FA"/>' +
          '</linearGradient>' +
          '<linearGradient id="duneGrad1" x1="0" y1="0" x2="1" y2="1">' +
            '<stop offset="0%" stop-color="#C4B5F5"/>' +
            '<stop offset="100%" stop-color="#8A6FE0"/>' +
          '</linearGradient>' +
          '<linearGradient id="duneGrad2" x1="0" y1="0" x2="1" y2="1">' +
            '<stop offset="0%" stop-color="#6D4FC9"/>' +
            '<stop offset="100%" stop-color="#3F2A7E"/>' +
          '</linearGradient>' +
        '</defs>' +
        '<rect width="400" height="250" fill="url(#desertSky)"/>' +
        '<circle cx="280" cy="90" r="38" fill="#FFFFFF" opacity="0.85"/>' +
        '<path d="M-50 250 Q100 130 260 190 T450 170 L450 250 Z" fill="url(#duneGrad1)"/>' +
        '<path d="M50 250 Q220 150 420 220 L420 250 Z" fill="url(#duneGrad2)" opacity="0.9"/>' +
        '<path d="M-20 250 Q160 180 320 250 Z" fill="#2B1B54" opacity="0.8"/>' +
        '<g fill="#2B1B54" transform="translate(180, 160) scale(0.65)">' +
          '<ellipse cx="30" cy="20" rx="14" ry="10"/>' +
          '<circle cx="48" cy="8" r="6"/>' +
          '<path d="M40 14 L46 8 L44 24 Z"/>' +
          '<line x1="22" y1="26" x2="20" y2="44" stroke="#2B1B54" stroke-width="3"/>' +
          '<line x1="26" y1="26" x2="28" y2="44" stroke="#2B1B54" stroke-width="3"/>' +
          '<line x1="36" y1="26" x2="34" y2="44" stroke="#2B1B54" stroke-width="3"/>' +
          '<line x1="40" y1="26" x2="42" y2="44" stroke="#2B1B54" stroke-width="3"/>' +
        '</g>' +
      '</svg>';
    },

    island: function (accentColor) {
      return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 250" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">' +
        '<defs>' +
          '<linearGradient id="islandSky" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#EFEAFD"/>' +
            '<stop offset="50%" stop-color="#DDD3FA"/>' +
            '<stop offset="100%" stop-color="#C4B5F5"/>' +
          '</linearGradient>' +
          '<linearGradient id="lagoonGrad" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#8A6FE0"/>' +
            '<stop offset="40%" stop-color="#6D4FC9"/>' +
            '<stop offset="100%" stop-color="#3F2A7E"/>' +
          '</linearGradient>' +
        '</defs>' +
        '<rect width="400" height="250" fill="url(#islandSky)"/>' +
        '<circle cx="310" cy="65" r="30" fill="#FFFFFF" opacity="0.8"/>' +
        '<rect x="0" y="135" width="400" height="115" fill="url(#lagoonGrad)"/>' +
        '<ellipse cx="140" cy="160" rx="90" ry="24" fill="#DDD3FA"/>' +
        '<ellipse cx="140" cy="155" rx="70" ry="16" fill="#A890EE" opacity="0.6"/>' +
        '<g stroke="#5336A8" stroke-width="2.5" fill="none">' +
          '<path d="M110 155 Q100 125 105 100"/>' +
          '<path d="M105 100 Q85 90 70 105"/><path d="M105 100 Q105 75 90 80"/>' +
          '<path d="M105 100 Q120 75 130 85"/><path d="M105 100 Q130 95 135 110"/>' +
        '</g>' +
        '<g fill="#3F2A7E" transform="translate(240, 140)">' +
          '<rect x="0" y="15" width="60" height="20" rx="4"/>' +
          '<polygon points="30,0 0,15 60,15"/>' +
          '<line x1="10" y1="35" x2="10" y2="55" stroke="#3F2A7E" stroke-width="3"/>' +
          '<line x1="50" y1="35" x2="50" y2="55" stroke="#3F2A7E" stroke-width="3"/>' +
          '<line x1="30" y1="35" x2="30" y2="55" stroke="#3F2A7E" stroke-width="3"/>' +
        '</g>' +
      '</svg>';
    },

    heritage: function (accentColor) {
      return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 250" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">' +
        '<defs>' +
          '<linearGradient id="heritSky" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#5336A8"/>' +
            '<stop offset="60%" stop-color="#8A6FE0"/>' +
            '<stop offset="100%" stop-color="#DDD3FA"/>' +
          '</linearGradient>' +
          '<linearGradient id="palaceGrad" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#DDD3FA"/>' +
            '<stop offset="100%" stop-color="#3F2A7E"/>' +
          '</linearGradient>' +
        '</defs>' +
        '<rect width="400" height="250" fill="url(#heritSky)"/>' +
        '<circle cx="200" cy="110" r="42" fill="#FFFFFF" opacity="0.8"/>' +
        '<g fill="#2B1B54" opacity="0.9">' +
          '<rect x="40" y="130" width="320" height="120"/>' +
          '<path d="M150 250 L150 170 Q200 135 250 170 L250 250 Z" fill="#DDD3FA"/>' +
          '<path d="M165 250 L165 180 Q200 150 235 180 L235 250 Z" fill="#2B1B54"/>' +
          '<path d="M175 130 C175 90 225 90 225 130 Z" fill="#3F2A7E"/>' +
          '<polygon points="200,65 198,90 202,90" fill="#DDD3FA"/>' +
          '<path d="M70 130 C70 100 105 100 105 130 Z" fill="#3F2A7E"/>' +
          '<path d="M295 130 C295 100 330 100 330 130 Z" fill="#3F2A7E"/>' +
          '<rect x="60" y="150" width="16" height="28" rx="8" fill="#5336A8"/>' +
          '<rect x="90" y="150" width="16" height="28" rx="8" fill="#5336A8"/>' +
          '<rect x="294" y="150" width="16" height="28" rx="8" fill="#5336A8"/>' +
          '<rect x="324" y="150" width="16" height="28" rx="8" fill="#5336A8"/>' +
        '</g>' +
      '</svg>';
    },

    snow: function (accentColor) {
      return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 250" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">' +
        '<defs>' +
          '<linearGradient id="snowSky" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#C4B5F5"/>' +
            '<stop offset="60%" stop-color="#EFEAFD"/>' +
            '<stop offset="100%" stop-color="#FFFFFF"/>' +
          '</linearGradient>' +
          '<linearGradient id="snowPeak" x1="0" y1="0" x2="1" y2="1">' +
            '<stop offset="0%" stop-color="#FFFFFF"/>' +
            '<stop offset="100%" stop-color="#DDD3FA"/>' +
          '</linearGradient>' +
        '</defs>' +
        '<rect width="400" height="250" fill="url(#snowSky)"/>' +
        '<circle cx="90" cy="70" r="28" fill="#FFFFFF" opacity="0.9"/>' +
        '<polygon points="50,250 180,60 310,250" fill="#5336A8"/>' +
        '<polygon points="180,60 140,115 180,105 220,115" fill="url(#snowPeak)"/>' +
        '<polygon points="170,250 280,80 390,250" fill="#6D4FC9" opacity="0.9"/>' +
        '<polygon points="280,80 250,125 280,118 310,125" fill="url(#snowPeak)"/>' +
        '<polygon points="-20,250 90,110 200,250" fill="#3F2A7E"/>' +
        '<polygon points="90,110 60,150 90,145 120,150" fill="url(#snowPeak)"/>' +
        '<path d="M-10 250 Q160 200 410 250 Z" fill="#DDD3FA"/>' +
        '<g fill="#2B1B54" opacity="0.75">' +
          '<polygon points="60,245 65,225 70,245"/>' +
          '<polygon points="80,248 87,220 94,248"/>' +
          '<polygon points="310,246 317,215 324,246"/>' +
          '<polygon points="335,248 340,230 345,248"/>' +
        '</g>' +
      '</svg>';
    },

    backwaters: function (accentColor) {
      return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 250" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">' +
        '<defs>' +
          '<linearGradient id="bwSky" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#EFEAFD"/>' +
            '<stop offset="60%" stop-color="#DDD3FA"/>' +
            '<stop offset="100%" stop-color="#C4B5F5"/>' +
          '</linearGradient>' +
          '<linearGradient id="bwWater" x1="0" y1="0" x2="0" y2="1">' +
            '<stop offset="0%" stop-color="#C4B5F5"/>' +
            '<stop offset="40%" stop-color="#8A6FE0"/>' +
            '<stop offset="100%" stop-color="#3F2A7E"/>' +
          '</linearGradient>' +
        '</defs>' +
        '<rect width="400" height="250" fill="url(#bwSky)"/>' +
        '<circle cx="280" cy="80" r="36" fill="#FFFFFF" opacity="0.85"/>' +
        '<rect y="140" width="400" height="110" fill="url(#bwWater)"/>' +
        '<g fill="#2B1B54" opacity="0.9">' +
          '<path d="M0 148 Q80 138 180 144 Q280 136 400 148 L400 152 L0 152 Z"/>' +
          '<path d="M40 145 Q44 95 65 70 Q62 95 48 145 Z"/>' +
          '<path d="M65 70 Q45 55 15 65 Q45 75 65 70 Z"/>' +
          '<path d="M65 70 Q60 45 68 25 Q75 50 65 70 Z"/>' +
          '<path d="M65 70 Q85 50 110 55 Q85 75 65 70 Z"/>' +
          '<path d="M65 70 Q90 75 115 85 Q85 90 65 70 Z"/>' +
          '<path d="M340 145 Q336 90 320 65 Q324 90 334 145 Z"/>' +
          '<path d="M320 65 Q340 50 370 60 Q340 70 320 65 Z"/>' +
          '<path d="M320 65 Q325 40 318 20 Q310 45 320 65 Z"/>' +
          '<path d="M320 65 Q300 45 275 50 Q300 70 320 65 Z"/>' +
        '</g>' +
        '<g fill="#2B1B54">' +
          '<path d="M120 185 Q140 195 240 195 Q260 195 275 180 Q250 188 200 188 Q140 188 120 185 Z" fill="#1D1533"/>' +
          '<path d="M140 186 Q145 160 190 160 Q235 160 245 186 Z" fill="#5336A8"/>' +
          '<path d="M150 186 L150 170 L235 170 L235 186 Z" fill="#DDD3FA" opacity="0.4"/>' +
          '<rect x="165" y="172" width="12" height="10" rx="2" fill="#FFFFFF" opacity="0.8"/>' +
          '<rect x="185" y="172" width="12" height="10" rx="2" fill="#FFFFFF" opacity="0.8"/>' +
          '<rect x="205" y="172" width="12" height="10" rx="2" fill="#FFFFFF" opacity="0.8"/>' +
          '<circle cx="260" cy="178" r="5" fill="#DDD3FA" opacity="0.6"/>' +
        '</g>' +
        '<path d="M40 210 Q90 206 140 210" stroke="#DDD3FA" stroke-width="1.5" opacity="0.4" fill="none"/>' +
        '<path d="M220 220 Q280 216 340 220" stroke="#DDD3FA" stroke-width="1.5" opacity="0.3" fill="none"/>' +
        '<path d="M100 232 Q180 228 260 232" stroke="#DDD3FA" stroke-width="1.5" opacity="0.35" fill="none"/>' +
      '</svg>';
    }
  };

  return {
    getSvg: function (key, accent) {
      if (svgs[key]) {
        return svgs[key](accent);
      }
      return svgs.hills(accent);
    }
  };
}));

