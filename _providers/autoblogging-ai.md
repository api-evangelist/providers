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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/autoblogging-ai/llms/autoblogging-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoblogging-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/autoblogging-ai/mcp/autoblogging-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autoblogging-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autoblogging-ai/mcp/autoblogging-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autoblogging-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autoblogging-ai/well-known/autoblogging-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoblogging-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoblogging-ai/hosts/autoblogging-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoblogging-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/autoblogging-ai/vendors/autoblogging-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autoblogging-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://dash.autoblogging.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://autoblogging.ai/team/
- group: auth
  href: https://artifacts.apis.io/autoblogging-ai/security/autoblogging-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoblogging-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autoblogging.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dash.autoblogging.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://autoblogging.ai/api-documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://autoblogging.ai/feature/quick-mode/
- group: operate
  title: ''
  type: Support
  url: https://autoblogging.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://autoblogging.ai/category/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://autoblogging.ai/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autoblogging.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autoblogging.ai/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/autoblogging-ai/terms/autoblogging-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autoblogging-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autoblogging-ai/privacy/autoblogging-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autoblogging-ai-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: The API documentation page is publicly accessible but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://autoblogging.ai/api-documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Autoblogging.ai is an AI-powered article writing and autoblogging platform that researches top-ranking content, generates SEO-optimized blog posts in bulk, fact-checks them, and auto‑publishes to WordPress and other platforms. Founded in 2022 by Vaibhav Sharda, it serves over 40,000 content creators across 38 languages, offering features like keyword research, AI‑generated images, and brand visibility tracking.
image: https://autoblogging.ai/wp-content/uploads/2023/06/IMG-20230625-WA0016.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at autoblogging.ai.
  name: Autoblogging.ai MCP Server
  slug: autoblogging-ai-mcp-yml
modified: '2026-11-02'
name: Autoblogging.ai
nav: Providers
network: true
overview: 'Autoblogging.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Content Creation, SEO, and Automation.


  Autoblogging.ai''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 21.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/autoblogging-ai/autoblogging-ai-2026-12-08T193352.png
security:
- kind: domain-security
  name: Autoblogging.ai Domain Security
  slug: autoblogging-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: autoblogging-ai
tags:
- Company
- Artificial Intelligence
- Content Creation
- SEO
- Automation
website: https://autoblogging.ai/
---
