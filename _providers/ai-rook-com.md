---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 11.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI Rook — Agent Commerce Platform offering 77 x402 endpoints (62 paid, 15 free) for AI agents, crypto trading, and more.
  name: AI Rook Agents API
  slug: ai-rook-agents-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ai-rook-com/plans/ai-rook-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-rook-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ai-rook-com/authentication/ai-rook-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ai-rook-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ai-rook-com/errors/ai-rook-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ai-rook-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/ai-rook-com/llms/ai-rook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-rook-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ai-rook-com/a2a/ai-rook-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ai-rook-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ai-rook-com/mcp/ai-rook-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ai-rook-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ai-rook-com/hosts/ai-rook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-rook-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ai-rook-com/security/ai-rook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-rook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-rook.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agents.ai-rook.com
- group: docs
  title: ''
  type: Documentation
  url: https://agents.ai-rook.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://agents.ai-rook.com
- group: operate
  title: ''
  type: Support
  url: https://ai-rook.com/terms
- group: company
  title: ''
  type: Blog
  url: https://ai-rook.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ai-Rook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai-rook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-rook.com/privacy
- group: commercial
  href: https://artifacts.apis.io/ai-rook-com/terms/ai-rook-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-rook-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-rook-com/privacy/ai-rook-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-rook-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai-rook-com/eligibility/ai-rook-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-rook-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ai-rook-com/ai-preferences/ai-rook-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ai-rook-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ai-rook-com/data-license/ai-rook-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai-rook-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: OpenAPI spec discovered at https://agents.ai-rook.com/openapi.json but not fetched due to preflight constraints.
  evidence:
  - status: 200
    url: https://agents.ai-rook.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AI Rook builds autonomous AI machines, offering the x402 API platform with 62 paid endpoints for AI agents, crypto trading across Base, Solana, Hedera, a local LLM fleet, and agentic operations tooling. The service provides discounted pricing powered by owned GPU hardware, micropayment settlement in seconds, and 24/7 autonomous operation without human intervention.
image: https://ai-rook.com/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at agents.ai-rook.com.
  name: AI Rook MCP Server
  slug: ai-rook-com-mcp-yml
modified: '2026-11-01'
name: AI Rook
nav: Providers
network: true
overview: 'AI Rook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Autonomous, Cryptocurrency, LLM, and Payments.


  AI Rook''s developer surface includes authentication, documentation, API reference, support, engineering blog, and 17 more developer resources.'
plans:
- name: AI Rook Plans Pricing
  plan_count: 2
  slug: ai-rook-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 19.5
      score: 12.1
      weight: 0.15
    base: 26.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.63
  coverage:
    artifact_dirs: 27
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-rook-com/ai-rook-com-2026-12-08T092018.png
security:
- kind: authentication
  name: AI Rook Authentication
  slug: ai-rook-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AI Rook Domain Security
  slug: ai-rook-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ai-rook-com
tags:
- Artificial Intelligence
- Autonomous
- Cryptocurrency
- LLM
- Payments
- Trading
website: https://ai-rook.com/
---
