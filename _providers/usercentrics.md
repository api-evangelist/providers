---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Usercentrics Agentic Access
  operation_count: 29
  slug: usercentrics-agentic-access
  summary_line: 29 operations · 16 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Hosted server-side Google Tag Manager service for first-party data collection, consent enforcement, and tag execution off the browser. Includes Meta Signals Gateway for the Meta Conversions API and co
  name: Usercentrics Server-Side Tagging (sGTM)
  slug: server-side-tagging
- baseURL: sdk://usercentrics.app
  baseurl_source: spec
  description: The CCPA API from Usercentrics — 1 operation(s) for ccpa.
  name: Usercentrics CCPA API
  phrasing_intents:
  - id: getCcpaData
    intent: Get the CCPA Do-Not-Sell signal
    question: Has the current user opted out of selling their data under CCPA?
  phrasing_ops: 1
  slug: usercentrics-ccpa-api
- baseURL: sdk://usercentrics.app
  baseurl_source: spec
  description: The Consent API from Usercentrics — 11 operation(s) for consent.
  name: Usercentrics Consent API
  phrasing_intents:
  - id: getCmpData
    intent: Get the CMP configuration
    question: What services are configured in the cookie consent manager?
  - id: getConsents
    intent: Get per-service consent state
    question: Which services has the user consented to?
  - id: cookiebotWithdraw
    intent: Withdraw all consent
    question: How do I revoke all user consent for the Cookiebot CMP?
  - id: cookiebotSubmitCustomConsent
    intent: Submit a custom consent decision
    question: Can I set preferences, statistics and marketing consent separately?
  - id: cookiebotGetConsent
    intent: Get the consent state flags
    question: What are the necessary, preferences, statistics and marketing consent flags?
  - id: cookiebotGetScript
    intent: Get a blocked script
    question: How do I fetch a script blocked until consent?
  - id: cookiebotRunScripts
    intent: Run consent-gated scripts
    question: How do I execute scripts that were gated on consent?
  - id: uiAcceptAll
    intent: Accept all services
    question: How do I grant consent for every configured service at once?
  phrasing_ops: 11
  slug: usercentrics-consent-api
- baseURL: https://app.usercentrics.eu
  baseurl_source: spec
  description: The Consent Mode API from Usercentrics — 1 operation(s) for consent mode.
  name: Usercentrics Consent Mode API
  phrasing_intents:
  - id: consentModeUpdate
    intent: Update Google Consent Mode signals
    question: How do I tell Google Consent Mode which ads and analytics storage a user allowed?
  phrasing_ops: 1
  slug: usercentrics-consent-mode-api
- baseURL: sdk://usercentrics.app
  baseurl_source: spec
  description: The Controller API from Usercentrics — 1 operation(s) for controller.
  name: Usercentrics Controller API
  phrasing_intents:
  - id: getControllerId
    intent: Get the consent controller ID
    question: Which controller ID identifies the current user's consent record?
  phrasing_ops: 1
  slug: usercentrics-controller-api
- baseURL: https://consent.cookiebot.com
  baseurl_source: spec
  description: The Dialog API from Usercentrics — 3 operation(s) for dialog.
  name: Usercentrics Dialog API
  phrasing_intents:
  - id: cookiebotShow
    intent: Show the Cookiebot consent dialog
    question: How do I pop up the Cookiebot consent dialog for a visitor?
  - id: cookiebotHide
    intent: Hide the Cookiebot consent dialog
    question: How do I hide the Cookiebot consent dialog?
  - id: cookiebotRenew
    intent: Force a re-prompt for consent
    question: How do I force users to re-consent to cookies?
  phrasing_ops: 3
  slug: usercentrics-dialog-api
- baseURL: https://app.usercentrics.eu
  baseurl_source: spec
  description: The GPP API from Usercentrics — 2 operation(s) for gpp.
  name: Usercentrics GPP API
  phrasing_intents:
  - id: gppPing
    intent: Check Global Privacy Platform readiness
    question: Is the Global Privacy Platform ready to serve consent strings?
  - id: gppGetGppData
    intent: Get the current Global Privacy Platform string
    question: What does the current Global Privacy Platform consent string contain?
  phrasing_ops: 2
  slug: usercentrics-gpp-api
- baseURL: sdk://usercentrics.app
  baseurl_source: spec
  description: The Lifecycle API from Usercentrics — 4 operation(s) for lifecycle.
  name: Usercentrics Lifecycle API
  phrasing_intents:
  - id: configureSdk
    intent: Initialize the App CMP SDK
    question: How do I initialize the App CMP SDK with a settings ID and a ruleset?
  - id: isReady
    intent: Check whether the App CMP SDK is ready
    question: Is the App CMP SDK fully initialized and ready to collect consent?
  - id: restoreUserSession
    intent: Restore a user's consent session across devices
    question: How do I restore a user's consent session from a controller ID on another device?
  - id: resetUser
    intent: Clear the current user's consent state
    question: How do I clear all stored consent state for the current user?
  phrasing_ops: 4
  slug: usercentrics-lifecycle-api
- baseURL: https://consent.cookiebot.com
  baseurl_source: spec
  description: The Scanner API from Usercentrics — 1 operation(s) for scanner.
  name: Usercentrics Scanner API
  phrasing_intents:
  - id: cookiebotLastReport
    intent: Get the latest Cookiebot scan results
    question: What did the most recent Cookiebot scan find on my site?
  phrasing_ops: 1
  slug: usercentrics-scanner-api
- baseURL: sdk://usercentrics.app
  baseurl_source: spec
  description: The TCF API from Usercentrics — 3 operation(s) for tcf.
  name: Usercentrics TCF API
  phrasing_intents:
  - id: getTcfData
    intent: Get the TCF 2.3 string and consent state
    question: What does the IAB TCF 2.3 string look like for my CMP?
  - id: tcfGetTCData
    intent: Invoke the getTCData callback
    question: How do I get the TCF 2.3 consent payload from the browser?
  - id: tcfAddEventListener
    intent: Add a TCF event listener
    question: How do I listen for changes to the TCF 2.3 consent state?
  phrasing_ops: 3
  slug: usercentrics-tcf-api
- baseURL: https://app.usercentrics.eu
  baseurl_source: spec
  description: The UI API from Usercentrics — 2 operation(s) for ui.
  name: Usercentrics UI API
  phrasing_intents:
  - id: uiShowFirstLayer
    intent: Show the first-layer consent banner
    question: How do I open the first-layer consent banner programmatically?
  - id: uiShowSecondLayer
    intent: Open the preference center
    question: How do I open the second-layer preference center?
  phrasing_ops: 2
  slug: usercentrics-ui-api
artifact_total: 88
collections:
- collection_type: open
  name: Usercentrics App CMP SDK API
  slug: open-usercentrics-app-cmp-sdk
- collection_type: open
  name: Usercentrics App CMP SDK CCPA API
  slug: open-usercentrics-ccpa-api
- collection_type: open
  name: Usercentrics App CMP SDK CCPA Consent API
  slug: open-usercentrics-consent-api
- collection_type: open
  name: Usercentrics App CMP SDK CCPA Consent Mode API
  slug: open-usercentrics-consent-mode-api
- collection_type: open
  name: Usercentrics App CMP SDK CCPA Controller API
  slug: open-usercentrics-controller-api
- collection_type: open
  name: Cookiebot CMP API
  slug: open-usercentrics-cookiebot-cmp
- collection_type: open
  name: Usercentrics App CMP SDK CCPA Dialog API
  slug: open-usercentrics-dialog-api
- collection_type: open
  name: Usercentrics App CMP SDK CCPA GPP API
  slug: open-usercentrics-gpp-api
- collection_type: open
  name: Usercentrics App CMP SDK CCPA Lifecycle API
  slug: open-usercentrics-lifecycle-api
- collection_type: open
  name: Usercentrics App CMP SDK CCPA Scanner API
  slug: open-usercentrics-scanner-api
- collection_type: open
  name: Usercentrics App CMP SDK CCPA TCF API
  slug: open-usercentrics-tcf-api
- collection_type: open
  name: Usercentrics App CMP SDK CCPA UI API
  slug: open-usercentrics-ui-api
- collection_type: open
  name: Usercentrics Web CMP V3 API
  slug: open-usercentrics-web-cmp-v3
common:
- group: other
  href: https://artifacts.apis.io/usercentrics/capabilities/usercentrics-capability-edges.yml
  title: Usercentrics Business Capability Map
  type: CapabilityMap
  url: capabilities/usercentrics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usercentrics/agentic-access/usercentrics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usercentrics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/usercentrics/security/usercentrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usercentrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usercentrics.com/
- group: start
  title: ''
  type: Portal
  url: https://docs.usercentrics.com/
- group: start
  title: ''
  type: Signup
  url: https://usercentrics.com/free-trial/
- group: commercial
  title: ''
  type: Pricing
  url: https://usercentrics.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/usercentrics/plans/usercentrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usercentrics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/usercentrics/rate-limits/usercentrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usercentrics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usercentrics/finops/usercentrics-finops.yml
  title: ''
  type: FinOps
  url: finops/usercentrics-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://usercentrics.com/knowledge-hub/
- group: operate
  title: ''
  type: Support
  url: https://support.usercentrics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usercentrics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usercentrics.com/terms-and-conditions/
- group: docs
  title: Legal Documents
  type: Documentation
  url: https://usercentrics.com/legal-documents/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Usercentrics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usercentrics/
- group: docs
  title: Cookiebot
  type: Documentation
  url: https://www.cookiebot.com/en/
- group: other
  href: https://artifacts.apis.io/usercentrics/privacy/usercentrics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usercentrics-privacy-policy.yml
created: '2026-05-25'
description: Usercentrics is a Munich-based consent management platform (CMP) and privacy compliance provider. Founded in 2017 and led by CEO Donna Dror, Usercentrics acquired Danish CMP Cookiebot (Cybot) in September 2021 and acquired MCP Manager in January 2026. The platform serves 2.4M+ websites and apps across 195 countries, processing 8.8B+ monthly consents. Products span Web CMP, App CMP, CTV CMP, Server-Side Tagging, Meta Signals Gateway, Preference Manager, Privacy Policy Generator, Compliance Scanners, and MCP Manager for AI governance.
features:
- description: Browser-side consent management for GDPR, CCPA, TCF 2.3, GPP, and DMA.
  name: Web CMP
- description: Native and cross-platform mobile consent SDKs (iOS, Android, Flutter, React Native, Unity).
  name: App CMP
- description: Connected-TV and OTT consent SDKs for tvOS and AndroidTV.
  name: CTV CMP
- description: Patented monthly website scanner that auto-detects cookies and trackers.
  name: Cookiebot Scanner
- description: Hosted sGTM for consent-aware first-party data collection.
  name: Server-Side Tagging
- description: Server-side Meta Conversions API forwarding aligned with consent.
  name: Meta Signals Gateway
- description: First-party preference center for granular subscriber data.
  name: Preference Manager
- description: Automated, multi-language, multi-regulation privacy policy authoring.
  name: Privacy Policy Generator
- description: Web and App scanners for ongoing compliance monitoring.
  name: Compliance Scanners
- description: Governance platform for Model Context Protocol data access by AI agents.
  name: MCP Manager
- description: Native integration with Google's consent signaling for Ads, Analytics, and GTM.
  name: Google Consent Mode v2
- description: Full IAB Transparency and Consent Framework support for ad-tech consent strings.
  name: IAB TCF 2.3
- description: Global Privacy Platform support for multi-jurisdiction consent signaling.
  name: IAB GPP
- description: 47+ supported languages with geotargeted banners.
  name: Multi-Language
finops:
- has_sources: true
  method: generated
  name: Usercentrics Finops
  primary_unit: ''
  service_category: Privacy & Compliance
  slug: usercentrics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/usercentrics.png
integrations:
- name: WordPress
- name: Shopify
- name: Wix
- name: HubSpot
- name: Square
- name: Duda
- name: Shopware
- name: eRecht24
- name: Joomla
- name: Webflow
- name: Squarespace
- name: GoDaddy
- name: Drupal
- name: TYPO3
- name: Magento
- name: WooCommerce
- name: Google Tag Manager
- name: Adobe Launch
- name: Google Ads (Consent Mode v2)
- name: Microsoft Advertising (UET Consent Mode)
- name: Meta Conversions API
- name: Flutter
- name: Unity Ads
- name: Adjust
- name: AppLovin
- name: ironSource
- name: Crashlytics
- name: Chartboost
- name: MineOS
- name: Kameleoon
- name: Optimizely
layout: provider
modified: '2026-05-25'
name: Usercentrics
nav: Providers
network: true
overview: 'Usercentrics publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including CCPA API, Consent API, Consent Mode API, and 8 more. Tagged areas include Privacy, Consent, CMP, Compliance, and GDPR.


  The Usercentrics catalog on APIs.io includes 1 Spectral governance ruleset.


  Usercentrics'' developer surface includes developer portal, signup flow, pricing, engineering blog, support, documentation, and 13 more developer resources.'
plans:
- name: Usercentrics Plans Pricing
  plan_count: 19
  slug: usercentrics-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: Usercentrics Rate Limits
  slug: usercentrics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Usercentrics API Rules
  rule_count: 38
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 4
  slug: usercentrics-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.79
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 13.6
    contract_quality: 49.1
    developer_ergonomics: 41.9
    discoverability: 69.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 70.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/usercentrics/usercentrics-2026-06-20T200655.png
security:
- kind: domain-security
  name: Usercentrics Domain Security
  slug: usercentrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usercentrics
solutions:
- description: Self-serve consent for solopreneurs and emerging businesses.
  name: Cookiebot Core
- description: Enterprise CMP with advanced customization, A/B testing, and analytics.
  name: Usercentrics Advanced
- description: Custom-priced offering for Connected TV and OTT applications.
  name: TV Premium
- description: Enterprise App CMP with API access, white labeling, and dedicated CSE.
  name: App Premium
tags:
- Privacy
- Consent
- CMP
- Compliance
- GDPR
- CCPA
- TCF
- GPP
- Cookies
- AI Governance
use_cases:
- description: Consent for ad-funded media operating across multiple regulations.
  name: Media and Publishing
- description: Consent-aware tagging for first-party conversion measurement.
  name: Retail and Ecommerce
- description: Granular consent records and audit trails for regulated industries.
  name: Banking and Finance
- description: HIPAA-ready consent flows for patient-facing properties.
  name: Healthcare
- description: TCF-compliant consent in mobile games and Unity-based titles.
  name: Gaming
- description: Compliant consent collection for EdTech platforms and learner data.
  name: Education
- description: In-car and connected-vehicle consent capture.
  name: Automotive
- description: Multi-region consent for global booking and loyalty platforms.
  name: Travel and Hospitality
- description: MCP Manager governance of agent access to enterprise data.
  name: AI Governance
website: https://usercentrics.com/
---
