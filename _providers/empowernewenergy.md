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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/empowernewenergy/hosts/empowernewenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/empowernewenergy-hosts.yml
- group: other
  href: https://artifacts.apis.io/empowernewenergy/vendors/empowernewenergy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/empowernewenergy-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://empowernewenergy.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://empowernewenergy.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://empowernewenergy.com/team
- group: auth
  href: https://artifacts.apis.io/empowernewenergy/security/empowernewenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empowernewenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://empowernewenergy.com
coverage:
  checked: '2026-12-01'
  detail: The provider's website hosts no publicly available OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://empowernewenergy.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Empower New Energy AS provides solar energy solutions across Africa, operating in Norway, Nigeria, Kenya and other markets. The company invests in solar and battery assets, aiming to accelerate the continent’s transition to clean, reliable and affordable energy. It offers project development, financing, operations and maintenance services, and engages with local communities through development programmes and impact initiatives.
image: https://newsite.empowernewenergy.com/__l5e/assets-v1/1b394284-415f-45c7-82cd-20e4f0907e4f/empower-social-preview.jpg
layout: provider
modified: '2026-12-01'
name: Empower New Energy AS
nav: Providers
network: true
overview: Empower New Energy AS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar Energy, Africa, Clean Energy, and Renewables.
random_paper: 27
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 5.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Empower New Energy AS Domain Security
  slug: empowernewenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: empowernewenergy
tags:
- Company
- Solar Energy
- Africa
- Clean Energy
- Renewables
website: https://empowernewenergy.com
---
