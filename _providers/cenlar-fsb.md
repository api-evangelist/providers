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
- description: Cenlar FSB provides mortgage servicing tools but does not expose a public developer API.
  name: Cenlar API
  slug: cenlar-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cenlar-fsb/hosts/cenlar-fsb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cenlar-fsb-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cenlar-fsb/security/cenlar-fsb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cenlar-fsb-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: Cenlar FSB offers mortgage servicing tools but no public developer API is documented.
  evidence:
  - status: 200
    url: https://www.cenlar.com
  reason: tenant-only
  state: none
created: '2026-11-29'
description: Cenlar Federal Savings Bank (Cenlar FSB) is a leading mortgage sub‑servicing company in the United States, managing portfolios representing billions of dollars in residential mortgages for banks, credit unions and other mortgage lenders. The firm provides loan servicing, escrow, tax, insurance and loan management tools, emphasizing operational efficiency, technology, and customer service. Cenlar’s website offers detailed information about its services, corporate values, privacy policy, terms of use, and contact options for clients and homeowners.
layout: provider
modified: '2026-11-29'
name: Cenlar Federal Savings Bank
nav: Providers
network: true
overview: Cenlar Federal Savings Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Subservicing, Financial Services, and Banking.
random_paper: 29
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.57
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cenlar Federal Savings Bank Domain Security
  slug: cenlar-fsb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cenlar-fsb
tags:
- Company
- Mortgage
- Subservicing
- Financial Services
- Banking
---
