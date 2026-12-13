/* Dotfiles-managed Firefox preferences for the Umbriel setup.
 *
 * Adapted with credit from Betterfox (MIT):
 * https://github.com/yokoffing/Betterfox (user.js v154)
 * Same philosophy: minimum effective dose, no breakage.
 * user.js re-applies on every start, overriding about:config/session
 * changes — edit this file for lasting changes.
 * Lines marked "local" are setup-specific, not from Betterfox.
 */

/* TELEMETRY & EXPERIMENTS OFF (SecureFox, trimmed to the load-bearing set) */
user_pref("datareporting.policy.dataSubmissionEnabled", false);
user_pref("datareporting.healthreport.uploadEnabled", false);
user_pref("datareporting.usage.uploadEnabled", false);
user_pref("toolkit.telemetry.enabled", false);
user_pref("toolkit.telemetry.unified", false);
user_pref("toolkit.telemetry.archive.enabled", false);
user_pref("toolkit.telemetry.newProfilePing.enabled", false);
user_pref("toolkit.telemetry.shutdownPingSender.enabled", false);
user_pref("toolkit.coverage.opt-out", true);
user_pref("browser.newtabpage.activity-stream.feeds.telemetry", false);
user_pref("browser.newtabpage.activity-stream.telemetry", false);
user_pref("app.shield.optoutstudies.enabled", false);
user_pref("app.normandy.enabled", false);
user_pref("nimbus.rollouts.enabled", false);
user_pref("breakpad.reportURL", "");
user_pref("browser.tabs.crashReporting.sendReport", false);
user_pref("browser.crashReports.unsubmittedCheck.enabled", false);

/* PRIVACY ESSENTIALS (no breakage) */
user_pref("privacy.globalprivacycontrol.enabled", true);
user_pref("network.dns.disablePrefetch", true);
user_pref("network.dns.disablePrefetchFromHTTPS", true);
user_pref("network.prefetch-next", false);
user_pref("browser.urlbar.speculativeConnect.enabled", false);
user_pref("browser.search.suggest.enabled", false);
user_pref("browser.urlbar.quicksuggest.enabled", false);
user_pref("permissions.default.desktop-notification", 2);
user_pref("permissions.default.geo", 2);
user_pref("signon.formlessCapture.enabled", false);
user_pref("signon.privateBrowsingCapture.enabled", false);
user_pref("browser.safebrowsing.downloads.remote.enabled", false);

/* DECLUTTER (PeskyFox picks) */
user_pref("browser.startup.homepage_override.mstone", "ignore");
user_pref("browser.aboutwelcome.enabled", false);
user_pref("browser.discovery.enabled", false);
user_pref("browser.shell.checkDefaultBrowser", false);
user_pref("extensions.getAddons.showPane", false);
user_pref("extensions.htmlaboutaddons.recommendations.enabled", false);
user_pref("browser.newtabpage.activity-stream.showSponsored", false);
user_pref("browser.newtabpage.activity-stream.showSponsoredTopSites", false);
user_pref("browser.newtabpage.activity-stream.feeds.section.topstories", false);
user_pref("browser.aboutConfig.showWarning", false);
user_pref("browser.compactmode.show", true);
user_pref("findbar.highlightAll", true);

/* AI FEATURES OFF */
user_pref("browser.ai.control.default", "blocked");
user_pref("browser.ml.enable", false);
user_pref("browser.ml.chat.enabled", false);
user_pref("browser.ml.chat.menu", false);
user_pref("browser.tabs.groups.smart.enabled", false);
user_pref("browser.ml.linkPreview.enabled", false);

/* FULLSCREEN WITHOUT THE CEREMONY */
user_pref("full-screen-api.transition-duration.enter", "0 0");
user_pref("full-screen-api.transition-duration.leave", "0 0");
user_pref("full-screen-api.warning.timeout", 0);

/* SMALL WORKFLOW FIXES */
user_pref("browser.bookmarks.openInTabClosesMenu", false);
user_pref("browser.download.open_pdf_attachments_inline", true);

/* LOCAL (this setup, not Betterfox) */
user_pref("toolkit.legacyUserProfileCustomizations.stylesheets", true);
user_pref("browser.tabs.closeWindowWithLastTab", false); // closing the last tab doesn't quit Firefox
user_pref("widget.use-xdg-desktop-portal.file-picker", true); // Luciole chooser via portal

/* OPTIONAL (uncomment to taste) */
//user_pref("browser.contentblocking.category", "strict"); // stronger tracking protection; can break rare sites
//user_pref("dom.security.https_only_mode", true); // can break HTTP-only LAN/dev services
//user_pref("general.smoothScroll", false); // 1:1 touchpad scrolling (see Betterfox Smoothfox.js for the smooth alternative)
