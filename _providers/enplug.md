---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://enplug.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.spectrio.com/acquisitions/enplug/ — a different registrable domain (enplug.com -> spectrio.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/enplug/security/enplug-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enplug-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enplug.com
- group: start
  title: ''
  type: Login
  url: https://login.enplug.com/
- group: operate
  title: ''
  type: Support
  url: https://www.spectrio.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.spectrio.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spectrio.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spectrio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spectrio.com/privacy-policy/
created: '2026-07-17'
description: Enplug is a cloud-based digital signage and content-management platform that powers communications on screens across retail, hospitality, corporate, and public-venue locations, with content apps for social feeds, dashboards, video, wayfinding, and menus managed from a central web dashboard. Enplug was acquired by Spectrio, and enplug.com now redirects to Spectrio's Enplug acquisition page; the legacy Enplug cloud login remains live at login.enplug.com. This API Evangelist profile was surfaced as a 500 Global portfolio lead; Enplug exposes no public developer API, SDK, or documentation surface, so this repo carries identity and domain-security signals only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enplug.png
layout: provider
modified: '2026-07-19'
name: Enplug
nav: Providers
network: true
overview: 'Enplug is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Signage, Content Management, Screens, and Retail.


  Enplug''s developer surface includes support, engineering blog, pricing, and 5 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.47
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enplug/enplug-2026-07-25T213414.png
security:
- kind: domain-security
  name: Enplug Domain Security
  slug: enplug-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enplug
tags:
- Company
- Digital Signage
- Content Management
- Screens
- Retail
- Hospitality
- Advertising
website: https://enplug.com
---
