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
  href: https://artifacts.apis.io/carbontrack/hosts/carbontrack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carbontrack-hosts.yml
- group: other
  href: https://artifacts.apis.io/carbontrack/vendors/carbontrack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carbontrack-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enervaro.com.au/terms-conditions-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enervaro.com.au/privacy-policy
- group: auth
  href: https://artifacts.apis.io/carbontrack/security/carbontrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbontrack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enervaro.com.au
coverage:
  checked: '2026-10-07'
  detail: No public developer documentation or machine‑readable API specification was found on the provider’s hosts.
  evidence:
  - status: 404
    url: https://api.enervaro.com.au/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Carbontrack (carbonTRACK) is an Australian technology company specializing in smart energy management systems and IoT solutions. Headquartered in Melbourne, it provides a patented intelligent energy management platform that enables users and providers to monitor, control and automate energy consumption, generation and storage, supporting a decentralized energy future.
image: https://cdn.prod.website-files.com/699d0a9fc8316b39f5c5d084/69b0e39412c3dce60a3693c7_f23e26c1b726546094947096737a85a0_enervaro-feature.png
layout: provider
modified: '2026-10-07'
name: Carbontrack
nav: Providers
network: true
overview: Carbontrack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, IoT, Smart Grid, and Australia.
random_paper: 2
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carbontrack/carbontrack-2026-11-03T123304.png
security:
- kind: domain-security
  name: Carbontrack Domain Security
  slug: carbontrack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carbontrack
tags:
- Company
- Energy
- IoT
- Smart Grid
- Australia
- Software-as-a-Service
website: https://enervaro.com.au
---
