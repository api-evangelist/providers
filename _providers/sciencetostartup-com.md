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
  href: https://artifacts.apis.io/sciencetostartup-com/hosts/sciencetostartup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sciencetostartup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sciencetostartup-com/vendors/sciencetostartup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sciencetostartup-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sciencetostartup-com/security/sciencetostartup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sciencetostartup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sciencetostartup.com/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.sciencetostartup.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ScienceToStartup is a platform that aggregates and curates information about AI training data companies, paid work opportunities, and research initiatives. It provides daily scans, company profiles, and detailed reports on the state of AI data labs, helping users discover suppliers, understand terms, and explore research papers. The site offers searchable guides, company disclosures, and a marketplace for paid AI data collection projects, serving both researchers and industry participants.
image: https://sciencetostartup.com/assets/share/sciencetostartup-1200x630.png
layout: provider
modified: '2026-11-23'
name: ScienceToStartup
nav: Providers
network: true
overview: ScienceToStartup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data, Training, Research, and Marketplace.
random_paper: 28
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScienceToStartup Domain Security
  slug: sciencetostartup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sciencetostartup-com
tags:
- Artificial Intelligence
- Data
- Training
- Research
- Marketplace
- Platform
website: https://sciencetostartup.com/
---
