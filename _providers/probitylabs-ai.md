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
- description: Developer documentation for Probity Labs' MCP providing tools to screen Ethereum addresses and retrieve risk scores.
  name: Probity Wallet Reputation MCP
  slug: probity-wallet-reputation-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/probitylabs-ai/llms/probitylabs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/probitylabs-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/probitylabs-ai/hosts/probitylabs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/probitylabs-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/probitylabs-ai/vendors/probitylabs-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/probitylabs-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/probitylabs-ai/security/probitylabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probitylabs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://probitylabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.probitylabs.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.probitylabs.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.probitylabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.probitylabs.ai/privacy
coverage:
  checked: '2026-11-21'
  detail: Docs page loads via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://www.probitylabs.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Probity Labs provides an AI‑powered risk scoring platform that evaluates Ethereum wallet activity for sanctions exposure, counterparty risk, and illicit behavior. Their Probity Score delivers clear, explainable metrics to help businesses defend interactions, offering transparent screening, compliance insights, and actionable risk assessments for crypto transactions.
layout: provider
modified: '2026-11-21'
name: Probity Labs
nav: Providers
network: true
overview: 'Probity Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Cryptocurrency, Risk Management, Compliance, and Artificial Intelligence.


  Probity Labs'' developer surface includes documentation, pricing, and 7 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Probity Labs Domain Security
  slug: probitylabs-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: probitylabs-ai
tags:
- Finance
- Cryptocurrency
- Risk Management
- Compliance
- Artificial Intelligence
website: https://probitylabs.ai/
---
