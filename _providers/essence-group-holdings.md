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
  href: https://artifacts.apis.io/essence-group-holdings/hosts/essence-group-holdings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/essence-group-holdings-hosts.yml
- group: other
  href: https://artifacts.apis.io/essence-group-holdings/vendors/essence-group-holdings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/essence-group-holdings-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://essencehealth.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://essencehealth.ai/privacy
- group: auth
  href: https://artifacts.apis.io/essence-group-holdings/security/essence-group-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/essence-group-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.essencehealthcare.com/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found at the provider's API hosts.
  evidence:
  - status: 404
    url: https://api.essencehealth.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Essence Health provides an AI‑powered health ecosystem connecting clinics, families and everyday health data. Their platform includes Essence Health Connect for practitioners, the Essence Health App for individuals, and the Essence Ring wearable. Operating in Canada, the USA and India, they serve millions of practitioners and patients, offering practice management, telehealth, EHR integration and AI‑driven insights while emphasizing data privacy and HIPAA compliance.
image: https://essencehealth.ai/img/og.jpg
layout: provider
modified: '2026-12-01'
name: Essence Health
nav: Providers
network: true
overview: 'Essence Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Artificial Intelligence, Healthcare, Platform, and Canada.


  Essence Health''s developer surface includes support and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.46
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    - india
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Essence Health Domain Security
  slug: essence-group-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: essence-group-holdings
tags:
- Health
- Artificial Intelligence
- Healthcare
- Platform
- Canada
- USA
- India
website: https://www.essencehealthcare.com/
---
