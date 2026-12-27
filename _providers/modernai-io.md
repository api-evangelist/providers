---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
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
    openapi_examples: documented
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
  score: 14.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free, read-only remote Model Context Protocol server (streamable HTTP) from Modern AI that returns a brand's AI Recommendation Rate and Recommendation Inclusion Rate, category, measured date and publi
  name: Modern Discovery MCP (AI Brand Recommendation Rate)
  slug: modern-discovery-mcp
- description: Public brand records on discovery.modernai.io; per its llms.txt every brand page has HTML, Markdown (?format=md or Accept text/markdown) and JSON (?format=json) forms, carrying the brand's Recommendat
  name: Modern Discovery Public Brand Records
  slug: modern-discovery-public-records
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/modernai-io/rate-limits/modernai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modernai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/modernai-io/plans/modernai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modernai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/modernai-io/conventions/modernai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modernai-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/modernai-io/authentication/modernai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modernai-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/modernai-io/llms/modernai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modernai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/modernai-io/llms/modernai-io-discovery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modernai-io-discovery-llms.txt
- group: agent
  href: https://artifacts.apis.io/modernai-io/mcp/modernai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modernai-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/modernai-io/hosts/modernai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/modernai-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/modernai-io/vendors/modernai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/modernai-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://modernai.io/
- group: auth
  href: https://artifacts.apis.io/modernai-io/security/modernai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modernai-io-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://modernai.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://modernai.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://modernai.io/extensions/hostlens/guides
- group: operate
  title: ''
  type: Support
  url: https://modernai.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://try.modernai.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modernai.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modernai.io/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://modernai.io/trust
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/modern-ai/
- group: company
  title: ''
  type: About
  url: https://modernai.io/about
created: '2026-12-24'
description: Modern AI Inc. (modernai.io) is an Atlanta-based company making AI search visibility software, a field also called generative engine optimization (GEO). Its Modern Discovery product measures whether ChatGPT, Gemini, Claude, Perplexity and Google's AI answers recommend a brand, which competitor they choose instead, and why; Modern Gravity maps how a business runs (metrics, drivers, workflows and terms) so frontier AI can reason about it, powering its Agentic BI offering; and Modern Friction finds customer friction that suppresses retention. It also publishes Chrome extensions such as HostLens and the AI Shortlist leaderboard. It was surfaced via the MCP registry under the name 'Modern AI Brand Recommendation Rate' and is not affiliated with modern.ai.
examples:
- key_count: 6
  name: Modern AI Inc. Mcp Tools List
  slug: modernai-io-mcp-tools-list
image: https://modernai.io/images/logo-mark.png
json_schemas:
- name: get_recommendation_rate_methodology input
  property_count: 0
  slug: modernai-io-get-recommendation-rate-methodology-input
- name: lookup_brand_recommendation_rate input
  property_count: 1
  slug: modernai-io-lookup-brand-recommendation-rate-input
layout: provider
mcp_servers:
- description: Remote MCP server at w0-mcp-server.modernai.workers.dev over streamable HTTP; 2 tools listed.
  name: Modern Discovery MCP (AI Brand Recommendation Rate)
  slug: modernai-w0-brand-gate
modified: '2026-12-24'
name: Modern AI Inc.
nav: Providers
network: true
overview: 'Modern AI Inc. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Search Visibility, Generative Engine Optimization, Brand Monitoring, and Artificial Intelligence.


  Modern AI Inc.''s developer surface includes authentication, engineering blog, pricing, documentation, support, signup flow, and 15 more developer resources.'
plans:
- name: Modern AI Inc. Plans Pricing
  plan_count: 7
  slug: modernai-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Modern AI Inc. Rate Limits
  slug: modernai-io-rate-limits
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 66.0
    catalog_earned_first_party: 20.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 22.1
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Modern AI Inc. Authentication
  slug: modernai-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Modern AI Inc. Domain Security
  slug: modernai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: modernai-io
tags:
- Company
- AI Search Visibility
- Generative Engine Optimization
- Brand Monitoring
- Artificial Intelligence
- Business Intelligence
- Marketing
- MCP
website: https://modernai.io/
---
