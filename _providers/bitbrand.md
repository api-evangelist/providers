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
- description: Bitbrand digital marketplace API
  name: Bitbrand API
  slug: bitbrand-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bitbrand/hosts/bitbrand-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitbrand-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitbrand/vendors/bitbrand-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitbrand-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitbrand.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitbrand.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bitbrand
- group: auth
  href: https://artifacts.apis.io/bitbrand/security/bitbrand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitbrand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitbrand.com/
- group: other
  href: https://artifacts.apis.io/bitbrand/privacy/bitbrand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitbrand-privacy-policy.yml
coverage:
  checked: '2026-09-28'
  detail: No OpenAPI or other machine-readable contract found on api.bitbrand.com or www.bitbrand.com.
  evidence:
  - status: 0
    url: https://api.bitbrand.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Bitbrand is a digital marketplace specializing in watch faces and collectible digital art. The platform showcases a variety of themed collections, ranging from kawaii characters to collaborations with artists and brands. Users can browse, purchase, and download watch face designs for smart devices, with detailed artist profiles and licensing information provided for each collection.
layout: provider
modified: '2026-09-28'
name: Bitbrand
nav: Providers
network: true
overview: Bitbrand is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 38
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 8.7
  provenance:
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitbrand/bitbrand-2026-10-11T102401.png
security:
- kind: domain-security
  name: Bitbrand Domain Security
  slug: bitbrand-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitbrand
tags:
- Company
website: https://www.bitbrand.com/
---
