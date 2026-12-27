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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/inquisient/well-known/inquisient-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inquisient-well-known.yml
- group: other
  href: https://artifacts.apis.io/inquisient/hosts/inquisient-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inquisient-hosts.yml
- group: other
  href: https://artifacts.apis.io/inquisient/vendors/inquisient-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inquisient-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inquisient.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://inquisient.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://inquisient.com/leadership/
- group: auth
  href: https://artifacts.apis.io/inquisient/security/inquisient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inquisient-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inquisient.com/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found after probing known hosts.
  evidence:
  - status: 0
    url: https://api.inquisient.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: InQuisient provides an enterprise strategic planning and portfolio management platform that integrates data integration, metadata management, enterprise architecture, technology asset management, risk modeling, and process optimization. The platform is used by architects, directors, managers, and executives in federal agencies, transportation and logistics, higher education, and communication service providers. It supports agile business planning and digital transformation initiatives across large organizations.
image: https://inquisient.com/wp-content/uploads/InQuisient-Featured-Image.jpg
layout: provider
modified: '2026-12-04'
name: InQuisient
nav: Providers
network: true
overview: InQuisient is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Strategic Planning, Portfolio Management, Enterprise Architecture, Data Management, and Risk Modeling.
random_paper: 17
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 13.3
      score: 9.3
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.28
  coverage:
    artifact_dirs: 8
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
    - north-america
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inquisient/inquisient-2026-12-08T220704.png
security:
- kind: domain-security
  name: InQuisient Domain Security
  slug: inquisient-domain-security
  summary_line: TLSv1.3
slug: inquisient
tags:
- Strategic Planning
- Portfolio Management
- Enterprise Architecture
- Data Management
- Risk Modeling
- Process Optimization
- Agile Delivery
- Federal Government
website: https://inquisient.com/
---
