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
  href: https://artifacts.apis.io/paianjenul-ro/llms/paianjenul-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paianjenul-ro-llms.txt
- group: agent
  href: https://artifacts.apis.io/paianjenul-ro/well-known/paianjenul-ro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paianjenul-ro-well-known.yml
- group: other
  href: https://artifacts.apis.io/paianjenul-ro/hosts/paianjenul-ro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paianjenul-ro-hosts.yml
- group: other
  href: https://artifacts.apis.io/paianjenul-ro/vendors/paianjenul-ro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paianjenul-ro-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paianjenul.ro/privacy
- group: auth
  href: https://artifacts.apis.io/paianjenul-ro/security/paianjenul-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paianjenul-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paianjenul.ro/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at the API host and no documentation host is known.
  evidence:
  - status: dns_error
    url: https://api.paianjenul.ro/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: paianjenul.ro is a Romanian OSINT platform that investigates corporate networks, administrators, and financial data. It provides free basic searches of company records, financial statements, VAT checks, and sanctions, with a Pro tier offering advanced filters, export, monitoring, and API access for up to 100 daily checks. The service aims to uncover hidden connections and potential tax evasion schemes across Romanian firms.
layout: provider
modified: '2026-11-20'
name: paianjenul.ro
nav: Providers
network: true
overview: paianjenul.ro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include OSINT, Romania, Corporate, and Finance.
random_paper: 13
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 5.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: paianjenul.ro Domain Security
  slug: paianjenul-ro-domain-security
  summary_line: TLSv1.3
slug: paianjenul-ro
tags:
- OSINT
- Romania
- Corporate
- Finance
website: https://paianjenul.ro/
---
