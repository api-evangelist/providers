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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/extreme-ip-lookup/hosts/extreme-ip-lookup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/extreme-ip-lookup-hosts.yml
- group: auth
  href: https://artifacts.apis.io/extreme-ip-lookup/security/extreme-ip-lookup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extreme-ip-lookup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://extreme-ip-lookup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://extreme-ip-lookup.com/
- group: docs
  title: ''
  type: APIReference
  url: https://extreme-ip-lookup.com/json/?key=demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://extreme-ip-lookup.com/terms-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://extreme-ip-lookup.com/terms-privacy
- group: operate
  title: ''
  type: Support
  url: mailto:info@extreme-ip-lookup.com
- group: commercial
  href: https://artifacts.apis.io/extreme-ip-lookup/terms/extreme-ip-lookup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/extreme-ip-lookup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/extreme-ip-lookup/privacy/extreme-ip-lookup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/extreme-ip-lookup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/extreme-ip-lookup/eligibility/extreme-ip-lookup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/extreme-ip-lookup-eligibility.yml
coverage:
  checked: '2026-10-26'
  detail: The provider offers an API but does not publish any machine‑readable contract such as OpenAPI, AsyncAPI, GraphQL SDL, gRPC proto or WSDL.
  evidence:
  - status: 200
    url: https://extreme-ip-lookup.com/json/?key=demo
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Extreme IP Lookup provides a geolocation API that returns detailed information about IP addresses, including type (Business, Education, Residential), name, and associated website when available. Users can retrieve data in JSON, JSONP, or CSV formats via simple HTTP GET requests. An API key is required for access, obtainable through a subscription package. The service is operated from Amsterdam, Netherlands and emphasizes privacy and data security.
image: https://extreme-ip-lookup.com/img/extreme-ip-lookup.com.eipl-wide-share-ogimage.png
layout: provider
modified: '2026-10-26'
name: Extreme IP Lookup
nav: Providers
network: true
overview: 'Extreme IP Lookup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geolocation, IP, Data, and Netherlands.


  Extreme IP Lookup''s developer surface includes documentation, API reference, support, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/extreme-ip-lookup/extreme-ip-lookup-2026-11-03T131740.png
security:
- kind: domain-security
  name: Extreme IP Lookup Domain Security
  slug: extreme-ip-lookup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: extreme-ip-lookup
tags:
- Company
- Geolocation
- IP
- Data
- Netherlands
website: https://extreme-ip-lookup.com/
---
