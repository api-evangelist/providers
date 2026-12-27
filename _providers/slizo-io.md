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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Slizo MCP provides tools to create and manage AI‑generated TikTok slideshow content via a custom MCP server.
  name: Slizo MCP
  slug: slizo-mcp
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/slizo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/slizo-io/plans/slizo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slizo-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/slizo-io/llms/slizo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slizo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/slizo-io/mcp/slizo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/slizo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/slizo-io/mcp/slizo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slizo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/slizo-io/well-known/slizo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slizo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/slizo-io/hosts/slizo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slizo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/slizo-io/vendors/slizo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slizo-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slizo.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slizo.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.slizo.io/pricing
- group: start
  title: ''
  type: Login
  url: https://www.slizo.io/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.slizo.io/blog
- group: auth
  href: https://artifacts.apis.io/slizo-io/security/slizo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slizo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.slizo.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.slizo.io/docs
coverage:
  checked: '2026-12-19'
  detail: Documentation exists at https://www.slizo.io/docs but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC specifications.
  evidence:
  - status: 200
    url: https://www.slizo.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Slizo provides an automated TikTok marketing platform for SaaS products, creating AI‑generated slideshow videos that are posted directly to TikTok. Users submit a product URL, the service analyses the site, generates hook ideas, visuals, captions and hashtags, and can schedule and publish the content automatically. The platform offers a free starter tier with three slideshows and paid plans for higher volume, targeting founders and growth teams looking to boost visibility on TikTok without manual content creation.
image: https://www.slizo.io/opengraph-image.png?ad1851c9b53a57df
layout: provider
mcp_servers:
- description: Remote MCP server at www.slizo.io requiring OAuth.
  name: Slizo MCP Server
  slug: slizo-io-mcp-yml
modified: '2026-12-19'
name: Slizo
nav: Providers
network: true
overview: 'Slizo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Marketing, TikTok, Automation, and Artificial Intelligence.


  Slizo''s developer surface includes pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: Slizo Plans Pricing
  plan_count: 2
  slug: slizo-io-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Slizo Domain Security
  slug: slizo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slizo-io
tags:
- Software-as-a-Service
- Marketing
- TikTok
- Automation
- Artificial Intelligence
website: https://www.slizo.io
---
