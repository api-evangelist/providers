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
    agent_card: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) for the Copywriting MCP knowledge base, authenticated with a bearer key from the copywriting.sh dashboard. The provider's agents.md documents fiv
  name: Copywriting MCP Server
  slug: copywriting-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/copywriting-sh/plans/copywriting-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/copywriting-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/copywriting-sh/conventions/copywriting-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/copywriting-sh-conventions.yml
- group: auth
  href: https://artifacts.apis.io/copywriting-sh/authentication/copywriting-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/copywriting-sh-authentication.yml
- group: agent
  href: https://artifacts.apis.io/copywriting-sh/llms/copywriting-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/copywriting-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/copywriting-sh/mcp/copywriting-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/copywriting-sh-mcp.yml
- group: other
  href: https://artifacts.apis.io/copywriting-sh/hosts/copywriting-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/copywriting-sh-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://copywriting.sh/blog
- group: company
  title: ''
  type: Website
  url: https://copywriting.sh/
- group: auth
  href: https://artifacts.apis.io/copywriting-sh/security/copywriting-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copywriting-sh-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://copywriting.sh/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://copywriting.sh/agents.md
- group: commercial
  title: ''
  type: Pricing
  url: https://copywriting.sh/#pricing
- group: start
  title: ''
  type: Login
  url: https://copywriting.sh/dashboard
- group: operate
  title: ''
  type: Support
  url: mailto:support@copywriting.sh
- group: commercial
  title: ''
  type: TermsOfService
  url: https://copywriting.sh/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://copywriting.sh/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/copywriting-sh/terms/copywriting-sh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/copywriting-sh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/copywriting-sh/privacy/copywriting-sh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/copywriting-sh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/copywriting-sh/eligibility/copywriting-sh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/copywriting-sh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/copywriting-sh/ai-preferences/copywriting-sh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/copywriting-sh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/copywriting-sh/data-license/copywriting-sh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/copywriting-sh-data-license.yml
created: '2026-11-04'
description: Copywriting MCP (copywriting.sh), operated by Tuple Development LLC, is a searchable copywriting knowledge base delivered to AI agents through a remote Model Context Protocol server (https://mcp.copywriting.sh/mcp) authenticated with a bearer key. The library holds 546 principles, 228 frameworks and 70 copywriter voice guides (release 2026-09-11); agents call tools such as search, get_principle, get_framework, get_voice and library_stats, then write the draft on their own model plan. Access is a one-time $49 purchase.
image: https://copywriting.sh/opengraph-image?b3c9593d3d06edce
layout: provider
mcp_servers:
- description: Provider-hosted remote MCP server for the Copywriting MCP knowledge base (copywriting principles, frameworks and copywriter voice guides). The service returns documents only; the connecting agent writ
  name: Copywriting MCP
  slug: copywriting-mcp
modified: '2026-11-04'
name: Copywriting MCP
nav: Providers
network: true
overview: 'Copywriting MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Copywriting, MCP, AI Agents, and Knowledge Base.


  Copywriting MCP''s developer surface includes authentication, engineering blog, documentation, getting-started guide, pricing, support, and 15 more developer resources.'
plans:
- name: Copywriting MCP Plans Pricing
  plan_count: 1
  slug: copywriting-sh-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Copywriting MCP Rate Limits
  slug: copywriting-sh-rate-limits
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 28.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Copywriting MCP Authentication
  slug: copywriting-sh-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Copywriting MCP Domain Security
  slug: copywriting-sh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: copywriting-sh
tags:
- Company
- Copywriting
- MCP
- AI Agents
- Knowledge Base
- Marketing
- Content Writing
website: https://copywriting.sh/
---
