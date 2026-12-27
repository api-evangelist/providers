---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Financial data MCP delivering market data, fundamentals, news, macro indicators, and US Congress disclosures.
  name: Unquant AI MCP
  slug: unquant-ai-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/unquant-ai/plans/unquant-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unquant-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unquant-ai/changelog/unquant-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unquant-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/unquant-ai/llms/unquant-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unquant-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/unquant-ai/well-known/unquant-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unquant-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/unquant-ai/hosts/unquant-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unquant-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unquant.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://unquant.ai/support
- group: auth
  title: ''
  type: Security
  url: https://unquant.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unquant.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://unquant.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://unquant.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://unquant.ai/changelog
- group: auth
  href: https://artifacts.apis.io/unquant-ai/security/unquant-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unquant-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unquant-ai/security/unquant-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unquant-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unquant.ai/
coverage:
  checked: '2026-11-27'
  detail: Provider documents an MCP API at https://unquant.ai/docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is publicly available.
  evidence:
  - status: 200
    url: https://unquant.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Unquant provides a Financial Data MCP (Machine-Readable API) designed for AI agents. It offers a single remote endpoint delivering normalized market data, company fundamentals, financial news, macroeconomic indicators, and US Congress transaction disclosures. The service enables agents to query comprehensive financial intelligence without managing multiple data sources, supporting use cases from investment analysis to regulatory monitoring.
image: https://unquant.ai/assets/social/unquant-social-card-v2.jpg
layout: provider
modified: '2026-11-27'
name: Unquant
nav: Providers
network: true
overview: 'Unquant is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Data, AI Agents, Market Data, and MCP.


  Unquant''s developer surface includes changelog, support, pricing, documentation, and 11 more developer resources.'
plans:
- name: Unquant Plans Pricing
  plan_count: 4
  slug: unquant-ai-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.6
      score: 29.1
      weight: 0.15
    base: 22.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unquant Domain Security
  slug: unquant-ai-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Unquant Vulnerability Disclosure
  slug: unquant-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: unquant-ai
tags:
- Company
- Financial Data
- AI Agents
- Market Data
- MCP
website: https://unquant.ai/
---
