(function () {
  'use strict';

  const MASTERPLAN_VERSION = 'v0.14.42';
  window.DX_MASTERPLAN_VERSION = MASTERPLAN_VERSION;

  function applyVersion() {
    document.querySelectorAll('[data-masterplan-version]').forEach((element) => {
      element.textContent = MASTERPLAN_VERSION;
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', applyVersion, { once: true });
  } else {
    applyVersion();
  }
}());
