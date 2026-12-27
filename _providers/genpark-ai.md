---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    mcp_registry_listing: listed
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GenPark's preview remote Model Context Protocol server. It speaks initialize, tools/list and tools/call anonymously, exposing product_research, product_comparison and creator_fit_score placeholder too
  name: GenPark MCP (preview)
  slug: genpark-mcp
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/genpark-ai/rate-limits/genpark-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/genpark-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/genpark-ai/plans/genpark-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genpark-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/genpark-ai/llms/genpark-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genpark-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/genpark-ai/mcp/genpark-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/genpark-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/genpark-ai/hosts/genpark-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/genpark-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/genpark-ai/vendors/genpark-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/genpark-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/genpark-ai/packages/genpark-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/genpark-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/genpark-ai/packages/genpark-ai-packages.yml
  title: ''
  type: Packages
  url: packages/genpark-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/genpark-ai/security/genpark-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genpark-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genpark.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://genpark.ai/mcp
- group: company
  title: ''
  type: Blog
  url: https://genpark.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://genpark.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genpark.ai/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genpark.ai/term
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Alpha-Park
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://genpark.ai/policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://genpark.ai/policy
created: '2026-12-24'
description: GenPark AI is a personal AI shopping agent that helps shoppers discover, compare and decide on products, and helps emerging Asian direct-to-consumer brands reach global Gen Z consumers, with a shopper's Personal Agent working alongside brand Service Agents. Its developer surface is a preview Model Context Protocol endpoint at genpark.ai/mcp whose placeholder tools echo their inputs, plus a directory of MCP skill concepts published as stdio bundles from its Alpha-Park GitHub organization and listed in the MCP Registry (this record was first harvested from the GenPark Adaptive Batch Request Debouncer entry there).
image: https://genpark.ai/image/home/bg.webp
layout: provider
mcp_servers:
- description: Remote MCP server at genpark.ai; 3 tools listed.
  name: GenPark MCP (preview)
  slug: genpark-mcp-preview
modified: '2026-12-24'
name: GenPark AI
nav: Providers
network: true
overview: 'GenPark AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Shopping Agent, E-Commerce, Product Discovery, and MCP.


  GenPark AI''s developer surface includes documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: GenPark AI Plans Pricing
  plan_count: 2
  slug: genpark-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: GenPark AI Rate Limits
  slug: genpark-ai-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 22.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GenPark AI Domain Security
  slug: genpark-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genpark-ai
tags:
- Company
- AI Shopping Agent
- E-Commerce
- Product Discovery
- MCP
- Agents
- Social Commerce
website: https://genpark.ai/
---
