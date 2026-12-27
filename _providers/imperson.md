---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/imperson/plans/imperson-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imperson-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imperson/rate-limits/imperson-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imperson-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.imperson.com/
- group: company
  title: ''
  type: Blog
  url: https://www.imperson.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.imperson.com/blog-feed.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.imperson.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.imperson.com/privacy
- group: start
  title: Toolbox — free self-service chatbot builder
  type: SignUp
  url: https://toolbox.imperson.com
- group: design
  href: https://artifacts.apis.io/imperson/components/imperson-components.yml
  title: Imperson Toolbox chat widget loader
  type: Components
  url: components/imperson-components.yml
- group: agent
  href: https://artifacts.apis.io/imperson/mcp/imperson-mcp.yml
  title: Imperson Wix Site MCP
  type: MCPServer
  url: mcp/imperson-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imperson/llms/imperson-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imperson-llms.txt
- group: auth
  href: https://artifacts.apis.io/imperson/security/imperson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imperson-domain-security.yml
coverage:
  checked: '2026-08-14'
  detail: Imperson runs a real product API at api.imperson.com — it backs the company's own Toolbox app — but every path on it answers HTTP 401 behind an HTTP Basic challenge (realm "messaging.api"), there is no developer portal (/developers 404), docs.imperson.com 302s into a Google Workspace Drive, and the only route to the API on the whole nine-page marketing site is a "CONTACT SALES" form.
  evidence:
  - status: 401
    url: https://api.imperson.com/
  - status: 404
    url: https://www.imperson.com/developers
  - status: 302
    url: https://docs.imperson.com/
  - status: 400
    url: https://www.imperson.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Imperson is an enterprise conversational-AI company and creative studio that builds turnkey, premium chatbots to automate the customer journey through natural, two-way dialogue. Its platform spans lead generation, customer support, sales and e-commerce, and engagement/entertainment, with a conversation engine, dashboard analytics, and a knowledgebase, activating across channels including Facebook Messenger, Amazon Alexa, websites, SMS, Google Assistant, native apps, and phone. Imperson operates an enterprise-sales model (no public self-serve developer API is published) and has produced chatbot experiences for brands such as Disney, Microsoft, Amazon, National Geographic, and Universal. The company was surfaced as a Techstars portfolio company and profiled into the API Evangelist network.
image: https://static.wixstatic.com/media/dfeb02_6b88203b659746a59986fab720eb18e7~mv2.png/v1/fill/w_1000,h_1000,al_c/dfeb02_6b88203b659746a59986fab720eb18e7~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.imperson.com over HTTP; 9 tools listed.
  name: Imperson Wix Site MCP
  slug: imperson
modified: '2026-08-14'
name: Imperson
nav: Providers
network: true
overview: 'Imperson is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversational AI, Chatbots, Customer Service, and Lead Generation.


  Imperson''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
plans:
- name: Imperson Plans Pricing
  plan_count: 0
  slug: imperson-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Imperson Rate Limits
  slug: imperson-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 17.9
      score: 9.6
      weight: 0.15
    base: 11.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imperson/imperson-2026-07-25T222152.png
security:
- kind: authentication
  name: Imperson Authentication
  slug: imperson-authentication
  summary_line: http-basic/oauth2 · 2 schemes
- kind: domain-security
  name: Imperson Domain Security
  slug: imperson-domain-security
  summary_line: TLSv1.3 · HSTS
slug: imperson
tags:
- Company
- Conversational AI
- Chatbots
- Customer Service
- Lead Generation
- Sales Automation
- Enterprise
- MCP
website: https://www.imperson.com/
---
