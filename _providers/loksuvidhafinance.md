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
- group: agent
  href: https://artifacts.apis.io/loksuvidhafinance/llms/loksuvidhafinance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loksuvidhafinance-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loksuvidha.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loksuvidha.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://loksuvidha.com/category/news/
- group: other
  href: https://artifacts.apis.io/loksuvidhafinance/hosts/loksuvidhafinance-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/loksuvidhafinance-hosts.yml
- group: auth
  href: https://artifacts.apis.io/loksuvidhafinance/security/loksuvidhafinance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loksuvidhafinance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loksuvidha.com
coverage:
  detail: the company's own front door answers a browser with an anti-bot challenge, so nothing behind it is reachable by any reader
  evidence:
  - status: 403
    url: https://equityzen.com/company/loksuvidhafinance
  reason: bot-challenge
  state: none
created: '2026-12-06'
description: Loksuvidhafinance is a financial services company identified in the API Evangelist secondary‑market harvest. The stub entry provides a placeholder for future enrichment as more public information about the company, its products, and its APIs becomes available.
image: https://loksuvidha.com/wp-content/uploads/2022/12/E-riksha-Finance.png
layout: provider
modified: '2026-12-06'
name: Loksuvidhafinance
nav: Providers
network: true
overview: Loksuvidhafinance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Lending, Financial Services, Company, and E‑Rickshaw Finance.
random_paper: 6
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loksuvidhafinance/loksuvidhafinance-2026-12-08T225231.png
security:
- kind: domain-security
  name: Loksuvidhafinance Domain Security
  slug: loksuvidhafinance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loksuvidhafinance
tags:
- Finance
- Lending
- Financial Services
- Company
- E‑Rickshaw Finance
- Vehicle Financing
- Fintech
- Loans
website: https://loksuvidha.com
---
