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
  href: https://artifacts.apis.io/contovista/well-known/contovista-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contovista-well-known.yml
- group: other
  href: https://artifacts.apis.io/contovista/hosts/contovista-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contovista-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.contovista.com/en/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.contovista.com/en/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.contovista.com/aktuelles/news/
- group: auth
  href: https://artifacts.apis.io/contovista/security/contovista-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contovista-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contovista.com/
- group: commercial
  href: https://artifacts.apis.io/contovista/terms/contovista-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contovista-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/contovista/data-license/contovista-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contovista-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: No developer portal or API documentation found on contovista.com.
  evidence:
  - status: 200
    url: https://www.contovista.com
  reason: no-developer-program
  state: none
created: '2026-10-20'
description: Contovista provides data‑driven banking solutions powered by AI, offering a suite of products such as Personal Finance Manager, Carbon Footprint Manager, Multibanking, Business Finance Manager, Enrichment Engine and Smart Balance Optimiser. Their platform delivers transaction categorisation, client analytics and AI‑based liquidity optimisation for retail and corporate customers, helping banks and fintechs transform financial data into actionable insights.
image: https://www.contovista.com/wp-content/uploads/2022/11/Homepage2.png
layout: provider
modified: '2026-10-20'
name: Contovista
nav: Providers
network: true
overview: Contovista is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Artificial Intelligence, Fintech, Data Analytics, and Transaction Categorisation.
random_paper: 18
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 20.4
      score: 6.8
      weight: 0.15
    base: 6.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/contovista/contovista-2026-11-03T125224.png
security:
- kind: domain-security
  name: Contovista Domain Security
  slug: contovista-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: contovista
tags:
- Banking
- Artificial Intelligence
- Fintech
- Data Analytics
- Transaction Categorisation
website: https://contovista.com/
---
