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
    agent_skills: documented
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST endpoints under /api/v1 to list cartoon styles, submit text-to-image or image-to-image cartoon generation tasks, poll task status for R2 image URLs, and check remaining account credits.
  name: Toonderly REST API
  slug: toonderly-rest-api
- description: Remote Model Context Protocol server (stateless Streamable HTTP) exposing list_styles, generate_cartoon, get_generation_task and get_credits, plus an open-source npx stdio wrapper and Agent Skill.
  name: Toonderly MCP Server
  slug: toonderly-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aicartoongenerator-io/plans/aicartoongenerator-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aicartoongenerator-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aicartoongenerator-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aicartoongenerator-io/llms/aicartoongenerator-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aicartoongenerator-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aicartoongenerator-io/mcp/aicartoongenerator-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aicartoongenerator-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/aicartoongenerator-io/hosts/aicartoongenerator-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aicartoongenerator-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aicartoongenerator-io/vendors/aicartoongenerator-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aicartoongenerator-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/aicartoongenerator-io/packages/aicartoongenerator-io-packages.yml
  title: ''
  type: SDKs
  url: packages/aicartoongenerator-io-packages.yml
- group: build
  href: https://artifacts.apis.io/aicartoongenerator-io/packages/aicartoongenerator-io-packages.yml
  title: ''
  type: Packages
  url: packages/aicartoongenerator-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/aicartoongenerator-io/security/aicartoongenerator-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aicartoongenerator-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aicartoongenerator.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aicartoongenerator.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://aicartoongenerator.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://aicartoongenerator.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aicartoongenerator.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aicartoongenerator.io/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aicartoongenerator.io/mcp
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/CreamyMagic/toonderly-mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://aicartoongenerator.io/updates
- group: operate
  title: ''
  type: Support
  url: mailto:support@aicartoongenerator.io
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://aicartoongenerator.io/api/mcp
  - status: 200
    url: https://aicartoongenerator.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Toonderly (AI Cartoon Generator, aicartoongenerator.io) is a browser-based AI creative studio that turns photos and text prompts into cartoon images, reusable characters, animated videos and illustrated storybooks. For developers it publishes a remote MCP server (stateless Streamable HTTP, JSON-RPC 2.0), an open-source npx stdio wrapper and Agent Skill on GitHub, and a REST API under /api/v1 that lists styles, submits generation tasks, polls tasks and reports credit balance, authenticated with personal acg_live_ bearer keys that spend the same credits as the web account.
image: https://aicartoongenerator.io/preview.png?v=toonderly-oo-studio
layout: provider
mcp_servers:
- description: Remote MCP server at aicartoongenerator.io requiring an API key; 4 tools listed.
  name: Toonderly MCP Server
  slug: toonderly-mcp-server
modified: '2026-12-16'
name: Toonderly
nav: Providers
network: true
overview: 'Toonderly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Generation, Cartoons, and Anime.


  Toonderly''s developer surface includes documentation, pricing, engineering blog, changelog, support, and 14 more developer resources.'
plans:
- name: Toonderly Plans Pricing
  plan_count: 5
  slug: aicartoongenerator-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Toonderly Rate Limits
  slug: aicartoongenerator-io-rate-limits
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 17.9
      score: 8.2
      weight: 0.15
    base: 28.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toonderly Domain Security
  slug: aicartoongenerator-io-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: ai-cartoon-generator
  slug: aicartoongenerator-io-ai-cartoon-generator
  url: https://artifacts.apis.io/aicartoongenerator-io/skills/aicartoongenerator-io-ai-cartoon-generator.md
slug: aicartoongenerator-io
tags:
- Company
- Artificial Intelligence
- Image Generation
- Cartoons
- Anime
- MCP
- Creative Tools
- Generative AI
website: https://aicartoongenerator.io/
---
