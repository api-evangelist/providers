---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Desktop browser for macOS and Windows, organized around Spaces, Profiles, Tabs, Split View, and Themes. Built on Chromium.
  name: Arc Browser (Desktop)
  slug: desktop
- description: Mobile-first AI-augmented search and browsing experience that builds "Browse for Me" summary pages from a query. iOS and Android.
  name: Arc Search
  slug: search
- description: User-authored CSS and JavaScript overlays that customize the look and behavior of any website inside Arc. Authored from inside the browser rather than via a public REST API; can be shared via Boost li
  name: Arc Boosts
  slug: boosts
- description: Arc inherits the Chromium / Chrome Web Store extension model, so any Manifest V3 extension can be installed. There is no Arc-specific extension API beyond Chromium.
  name: Arc Chromium Extensions
  slug: extensions
- description: In-browser Developer Mode for engineers - exposes developer tools, extension management, and Portrait Mode for sharing in-progress work. Not a public API.
  name: Arc Developer Mode
  provenance: unpublished
  slug: developer-mode
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/arc-browser/plans/arc-browser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arc-browser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arc-browser/rate-limits/arc-browser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arc-browser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arc-browser/finops/arc-browser-finops.yml
  title: ''
  type: FinOps
  url: finops/arc-browser-finops.yml
- group: auth
  href: https://artifacts.apis.io/arc-browser/security/arc-browser-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arc-browser-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/arc-browser/security/arc-browser-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arc-browser-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arc-browser/security/arc-browser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arc-browser-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arc.net/
- group: other
  title: ''
  type: Company
  url: https://thebrowser.company/
- group: other
  title: ''
  type: ResourceCenter
  url: https://resources.arc.net/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-browser-company
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/browsercompany
- group: company
  title: ''
  type: Blog
  url: https://arc.net/blog
created: '2026-05-23'
description: Arc is a Chromium-based alternative web browser from The Browser Company, organized around Spaces, Profiles, Split View, Boosts (user-authored CSS/JS overlays), Easels, Notes, and Arc Search on mobile. Arc is primarily a consumer product without a broad public developer REST API. Developer surface area is limited to Developer Mode in the desktop browser, the underlying Chromium extension model, and user-created Boosts. The company has signalled that Arc's active product investment is winding down in favor of the successor product, Dia.
finops:
- has_sources: false
  method: generated
  name: Arc (The Browser Company) Finops
  primary_unit: ''
  service_category: API
  slug: arc-browser-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arc-browser.png
layout: provider
modified: '2026-05-23'
name: Arc (The Browser Company)
nav: Providers
network: true
overview: 'Arc (The Browser Company) is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Browser, Consumer, Chromium, Boosts, and The Browser Company.


  Arc (The Browser Company)''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Arc (The Browser Company) Plans Pricing
  plan_count: 1
  slug: arc-browser-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Arc (The Browser Company) Rate Limits
  slug: arc-browser-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 62.5
    operational_transparency: 14.3
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arc-browser/arc-browser-2026-06-20T172352.png
security:
- kind: domain-security
  name: Arc (The Browser Company) Domain Security
  slug: arc-browser-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arc (The Browser Company) Vulnerability Disclosure
  slug: arc-browser-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Arc (The Browser Company) Trust Center
  slug: arc-browser-trust-center
  summary_line: SOC 2, ISO 27001
slug: arc-browser
tags:
- Browser
- Consumer
- Chromium
- Boosts
- The Browser Company
website: https://arc.net/
---
