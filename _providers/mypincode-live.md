---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public REST API for Indian PIN code lookup, providing endpoints to retrieve PINs by location, address, or coordinates. No authentication required.
  name: My Pincode API
  slug: my-pincode-api
- baseURL: https://mypincode.live
  baseurl_source: declared
  description: mypincode API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: mypincode API
  slug: mypincode-live-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/mypincode-live/rules/mypincode-live-rules.yml
  title: ''
  type: Spectral
  url: rules/mypincode-live-rules.yml
- group: design
  href: https://artifacts.apis.io/mypincode-live/vocabulary/mypincode-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mypincode-live-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mypincode-live/conformance/mypincode-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mypincode-live-conformance.yml
- group: other
  href: https://artifacts.apis.io/mypincode-live/hosts/mypincode-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mypincode-live-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mypincode-live/security/mypincode-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mypincode-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mypincode.live
- group: docs
  title: ''
  type: Documentation
  url: https://mypincode.live/api-documentation
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mypincode.live/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mypincode.live/pages/privacy-policy
coverage:
  checked: '2026-12-10'
  detail: Documentation is static HTML without a downloadable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://mypincode.live/api-documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: My Pincode provides a public REST API that returns Indian postal PIN codes based on geographic queries or GPS coordinates. Users can retrieve the PIN for their current location, search by address, and obtain related postal information such as district, state, and nearby post offices. The service is free, requires no authentication, and is intended for developers building location‑aware applications targeting India.
image: https://mypincode.live/logo-512x512.webp
layout: provider
modified: '2026-12-10'
name: mypincode
nav: Providers
network: true
overview: 'mypincode is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, India, Postal, and Location.


  The mypincode catalog on APIs.io includes 1 Spectral governance ruleset.


  mypincode''s developer surface includes documentation and 8 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: mypincode API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: mypincode-live-rules
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 15.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.47
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: mypincode Domain Security
  slug: mypincode-live-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mypincode-live
tags:
- Company
- India
- Postal
- Location
website: https://mypincode.live
---
