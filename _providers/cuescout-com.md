---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, JSON-RPC) that runs CueScout's AI visibility checks from ChatGPT, Claude, Cursor, VS Code or any MCP client. Five checks (check_ai_visibility, check_ai_readiness, c
  name: CueScout MCP Server
  slug: cuescout-mcp-server
artifact_total: 23
common:
- group: operate
  href: https://artifacts.apis.io/cuescout-com/rate-limits/cuescout-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cuescout-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cuescout-com/plans/cuescout-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cuescout-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cuescout-com/conventions/cuescout-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cuescout-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cuescout-com/authentication/cuescout-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cuescout-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cuescout-com/scopes/cuescout-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cuescout-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cuescout-com/llms/cuescout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuescout-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cuescout-com/mcp/cuescout-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cuescout-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cuescout-com/well-known/cuescout-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cuescout-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cuescout-com/hosts/cuescout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cuescout-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cuescout-com/integrations/cuescout-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cuescout-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/cuescout-com/packages/cuescout-com-packages.yml
  title: ''
  type: SDKs
  url: packages/cuescout-com-packages.yml
- group: build
  href: https://artifacts.apis.io/cuescout-com/packages/cuescout-com-packages.yml
  title: ''
  type: Packages
  url: packages/cuescout-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/cuescout-com/security/cuescout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuescout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cuescout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cuescout.com/mcp
- group: build
  title: ''
  type: Integrations
  url: https://cuescout.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://cuescout.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cuescout.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cuescout.com/signup
- group: start
  title: ''
  type: Login
  url: https://cuescout.com/login
- group: operate
  title: ''
  type: Support
  url: https://cuescout.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cuescout.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cuescout.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cuescout.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cuescout
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getcuescout
- group: commercial
  href: https://artifacts.apis.io/cuescout-com/terms/cuescout-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuescout-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuescout-com/privacy/cuescout-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuescout-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuescout-com/eligibility/cuescout-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuescout-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cuescout-com/data-license/cuescout-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuescout-com-data-license.yml
created: '2026-11-04'
description: CueScout is an AI visibility tracking platform that runs a brand's buying questions on ChatGPT, Perplexity, Gemini, Claude, Grok and Google's AI Overviews / AI Mode, records whether each answer names the brand or a competitor, keeps the pages cited, and turns that into a queue of fixes. It also ships a remote MCP server (https://mcp.cuescout.com/mcp) for ChatGPT, Claude, Cursor and VS Code. Built and run by solo founder Telman Gadimov.
examples:
- key_count: 3
  name: CueScout Mcp Initialize Response
  slug: cuescout-com-mcp-initialize-response
- key_count: 3
  name: CueScout Mcp Tools List Response
  slug: cuescout-com-mcp-tools-list-response
image: https://cuescout.com/cuescout-og.png?v=20261009
json_schemas:
- name: check_ai_crawler_access input
  property_count: 1
  slug: cuescout-com-check-ai-crawler-access-input
- name: check_ai_readiness input
  property_count: 1
  slug: cuescout-com-check-ai-readiness-input
- name: check_ai_visibility input
  property_count: 5
  slug: cuescout-com-check-ai-visibility-input
- name: check_sitemap input
  property_count: 1
  slug: cuescout-com-check-sitemap-input
- name: get_ai_visibility input
  property_count: 2
  slug: cuescout-com-get-ai-visibility-input
- name: get_profile input
  property_count: 0
  slug: cuescout-com-get-profile-input
- name: get_prompt_answers input
  property_count: 2
  slug: cuescout-com-get-prompt-answers-input
- name: get_site_audit input
  property_count: 1
  slug: cuescout-com-get-site-audit-input
- name: get_todo input
  property_count: 2
  slug: cuescout-com-get-todo-input
- name: list_brands input
  property_count: 0
  slug: cuescout-com-list-brands-input
- name: list_citation_sources input
  property_count: 3
  slug: cuescout-com-list-citation-sources-input
- name: list_prompts input
  property_count: 2
  slug: cuescout-com-list-prompts-input
- name: list_todos input
  property_count: 2
  slug: cuescout-com-list-todos-input
- name: validate_structured_data input
  property_count: 1
  slug: cuescout-com-validate-structured-data-input
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cuescout.com requiring OAuth; 14 tools listed.
  name: CueScout MCP Server
  slug: cuescout-mcp-server
modified: '2026-11-04'
name: CueScout
nav: Providers
network: true
overview: 'CueScout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Visibility, Generative Engine Optimization, Brand Monitoring, and SEO.


  CueScout''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, and 24 more developer resources.'
plans:
- name: CueScout Plans Pricing
  plan_count: 5
  slug: cuescout-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: CueScout Rate Limits
  slug: cuescout-com-rate-limits
scopes:
- name: CueScout Scopes
  scope_count: 1
  slug: cuescout-com-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 37.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 66.4
    catalog_earned_first_party: 24.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 16.3
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CueScout Authentication
  slug: cuescout-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CueScout Domain Security
  slug: cuescout-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cuescout-com
tags:
- Company
- AI Visibility
- Generative Engine Optimization
- Brand Monitoring
- SEO
- Competitor Analysis
- MCP
website: https://cuescout.com/
---
