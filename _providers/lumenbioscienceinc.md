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
- description: API reference not publicly available; no machine-readable contract discovered.
  name: Lumen Bioscience API
  slug: lumen-bioscience-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/lumenbioscienceinc/hosts/lumenbioscienceinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumenbioscienceinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumenbioscienceinc/vendors/lumenbioscienceinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumenbioscienceinc-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.lumen.bio/news
- group: auth
  href: https://artifacts.apis.io/lumenbioscienceinc/security/lumenbioscienceinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumenbioscienceinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lumen.bio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lumen.bio/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lumen.bio/po-terms
- group: operate
  title: ''
  type: Contact
  url: https://www.lumen.bio/contact-us
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the API host.
  evidence:
  - status: 0
    url: https://api.lumen.bio/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Lumen Bioscience is a biotech company that uses patented spirulina-based technology to produce therapeutic proteins and biologics orally. Their platform enables faster, lower‑cost development of biologic drugs, with claims of $185M invested, 34 issued patents, and multiple collaborations. The company focuses on innovative oral biologics for human and animal health, offering a scalable, water‑based production system.
layout: provider
modified: '2026-12-15'
name: Lumenbioscienceinc
nav: Providers
network: true
overview: Lumenbioscienceinc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Biologics, Spirulina, Oral Therapeutics, and Company.
random_paper: 23
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lumenbioscienceinc Domain Security
  slug: lumenbioscienceinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lumenbioscienceinc
tags:
- Biotechnology
- Biologics
- Spirulina
- Oral Therapeutics
- Company
website: https://www.lumen.bio
---
