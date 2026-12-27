---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read-only Model Context Protocol server (Streamable HTTP, no authentication) that returns information about GetAgents - company overview, departments, ChatGPT ads tracking and management, FAQ -
  name: GetAgents MCP Server
  slug: getagents-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/getagents-io/plans/getagents-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getagents-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getagents-io/llms/getagents-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getagents-io-llms.txt
- group: other
  href: https://artifacts.apis.io/getagents-io/hosts/getagents-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getagents-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/getagents-io/security/getagents-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getagents-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getagents.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://getagents.io/en/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getagents.io/en/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getagents.io/en/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getagents-io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getagents.io/en/privacy/
created: '2026-12-25'
description: GetAgents (getagents.io) is a Türkiye-based AI marketing and sales platform that runs companies' marketing and sales operations with AI agents organised into departments and working in multiple languages. Its Ad Radar tracks sponsored ads shown inside ChatGPT answers (plus Google and Meta ads), and the company sets up and manages ChatGPT ads and offers GEO (generative engine optimization) for brand visibility in ChatGPT, Claude, Gemini and Perplexity. It publishes a public, read-only, unauthenticated remote MCP server and an llms.txt; it does not publish a REST API.
image: https://getagents.io/img/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at getagents.io over streamable HTTP; 5 tools listed.
  name: GetAgents MCP Server
  slug: getagents
modified: '2026-12-25'
name: GetAgents
nav: Providers
network: true
overview: 'GetAgents is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Marketing, and Advertising.


  GetAgents'' developer surface includes pricing and 9 more developer resources.'
plans:
- name: GetAgents Plans Pricing
  plan_count: 2
  slug: getagents-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: GetAgents Rate Limits
  slug: getagents-io-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GetAgents Domain Security
  slug: getagents-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getagents-io
tags:
- Company
- Artificial Intelligence
- AI Agents
- Marketing
- Advertising
- Sales
- MCP
- Generative Engine Optimization
website: https://getagents.io/
---
