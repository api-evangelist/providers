---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 1
apis:
- description: Provides programmatic access to Landmark Global shipping, tracking, customs and fulfillment services as described on the integrations page.
  name: Landmark Global API
  slug: landmark-global-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/landmark-global/hosts/landmark-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/landmark-global-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/landmarkglobal
- group: auth
  href: https://artifacts.apis.io/landmark-global/security/landmark-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landmark-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://landmarkglobal.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://landmarkglobal.com/eu/en/
- group: docs
  title: ''
  type: Documentation
  url: https://landmarkglobal.com/eu/en/integrations-technology/
- group: docs
  title: ''
  type: APIReference
  url: https://mercury.landmarkglobal.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://landmarkglobal.com/eu/en/about-us/
- group: operate
  title: ''
  type: Support
  url: https://landmarkglobal.com/eu/en/customer-support/
- group: company
  title: ''
  type: Blog
  url: https://landmarkglobal.com/eu/en/news-insights/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://landmarkglobal.com/eu/en/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://landmarkglobal.com/eu/en/privacy-policy/
coverage:
  checked: '2026-10-28'
  detail: Documentation describes API capabilities but provides no machine‑readable OpenAPI, GraphQL or other contract.
  evidence:
  - status: 404
    url: https://api.landmarkglobal.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Landmark Global provides cross‑border e‑commerce logistics, offering parcel delivery, customs clearance, fulfillment, and returns solutions across Europe, Asia, the US and Canada. Their platform integrates with merchants via APIs and a technology suite called Mercury, helping businesses expand globally with streamlined shipping and tracking services.
image: https://landmarkglobal.com/uploads/_1200x630_crop_center-center_82_none_ns/LandmarkGlobal_010_LogoFiltre.jpg?mtime=1782391230
layout: provider
modified: '2026-10-27'
name: Landmark Global
nav: Providers
network: true
overview: 'Landmark Global is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, E-Commerce, and Shipping.


  Landmark Global''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 7 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/landmark-global/landmark-global-2026-11-03T134629.png
security:
- kind: domain-security
  name: Landmark Global Domain Security
  slug: landmark-global-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: landmark-global
tags:
- Company
- Logistics
- E-Commerce
- Shipping
website: https://landmarkglobal.com/
---
