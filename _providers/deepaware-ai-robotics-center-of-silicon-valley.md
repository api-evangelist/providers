---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public, unauthenticated JSON endpoint documented in the Robotics Center llms.txt "For AI agents" section: GET /api/search?q=<query> returns up to 8 matching store products (slug, name, brand, category'
  name: Robotics Center Product Search API
  slug: product-search-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/deepaware-ai-robotics-center-of-silicon-valley/conventions/deepaware-ai-robotics-center-of-silicon-valley-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deepaware-ai-robotics-center-of-silicon-valley-conventions.yml
- group: auth
  href: https://artifacts.apis.io/deepaware-ai-robotics-center-of-silicon-valley/authentication/deepaware-ai-robotics-center-of-silicon-valley-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepaware-ai-robotics-center-of-silicon-valley-authentication.yml
- group: agent
  href: https://artifacts.apis.io/deepaware-ai-robotics-center-of-silicon-valley/llms/deepaware-ai-robotics-center-of-silicon-valley-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepaware-ai-robotics-center-of-silicon-valley-llms.txt
- group: agent
  href: https://artifacts.apis.io/deepaware-ai-robotics-center-of-silicon-valley/mcp/deepaware-ai-robotics-center-of-silicon-valley-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deepaware-ai-robotics-center-of-silicon-valley-mcp.yml
- group: other
  href: https://artifacts.apis.io/deepaware-ai-robotics-center-of-silicon-valley/hosts/deepaware-ai-robotics-center-of-silicon-valley-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepaware-ai-robotics-center-of-silicon-valley-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepaware-ai-robotics-center-of-silicon-valley/vendors/deepaware-ai-robotics-center-of-silicon-valley-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepaware-ai-robotics-center-of-silicon-valley-vendors.yml
- group: auth
  href: https://artifacts.apis.io/deepaware-ai-robotics-center-of-silicon-valley/security/deepaware-ai-robotics-center-of-silicon-valley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepaware-ai-robotics-center-of-silicon-valley-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.roboticscenter.ai/
- group: company
  title: ''
  type: About
  url: https://www.roboticscenter.ai/about
- group: docs
  title: ''
  type: Documentation
  url: https://www.roboticscenter.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://www.roboticscenter.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.roboticscenter.ai/news
- group: operate
  title: ''
  type: Forum
  url: https://www.roboticscenter.ai/forum
- group: operate
  title: ''
  type: Support
  url: https://www.roboticscenter.ai/contact
- group: start
  title: ''
  type: Login
  url: https://www.roboticscenter.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roboticscenter.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roboticscenter.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roboticscenter/
- group: other
  title: ''
  type: X
  url: https://x.com/RoboticsCtr
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@roboticscentersv
created: '2026-12-15'
description: Robotics Center (operated by DeepAware, Inc., a Y Combinator-backed company) is a San Francisco Bay Area robotics lab and marketplace where research teams buy or lease humanoids, robotic arms, dexterous hands and quadrupeds with US-based engineering support. It also offers teleoperation data collection services and datasets, reinforcement-learning environments and evaluation, and its RL² stack spanning hardware, data and evaluation for robot AI and imitation learning research. The company does not publish a public developer API.
examples:
- key_count: 5
  name: DeepAware AI (Robotics Center of Silicon Valley) Product Search Response
  slug: deepaware-ai-robotics-center-of-silicon-valley-product-search-response
image: https://www.roboticscenter.ai/assets/og/home.png
layout: provider
mcp_servers:
- description: Robotics Center documents CenterOS MCP, a local stdio MCP server that bridges Claude Code, Claude Desktop, Cursor and Windsurf to the CenterOS platform Action Layer (datasets, training, models, fleet,
  name: CenterOS MCP (centeros-mcp)
  slug: centeros-mcp-centeros-mcp
modified: '2026-12-15'
name: DeepAware AI (Robotics Center of Silicon Valley)
nav: Providers
network: true
overview: 'DeepAware AI (Robotics Center of Silicon Valley) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Humanoid Robots, Robot Leasing, and Robot Learning.


  DeepAware AI (Robotics Center of Silicon Valley)''s developer surface includes authentication, documentation, engineering blog, support, YouTube channel, and 15 more developer resources.'
plans:
- name: DeepAware AI (Robotics Center of Silicon Valley) Plans Pricing
  plan_count: 0
  slug: deepaware-ai-robotics-center-of-silicon-valley-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: DeepAware AI (Robotics Center of Silicon Valley) Rate Limits
  slug: deepaware-ai-robotics-center-of-silicon-valley-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.5
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DeepAware AI (Robotics Center of Silicon Valley) Authentication
  slug: deepaware-ai-robotics-center-of-silicon-valley-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DeepAware AI (Robotics Center of Silicon Valley) Domain Security
  slug: deepaware-ai-robotics-center-of-silicon-valley-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deepaware-ai-robotics-center-of-silicon-valley
tags:
- Company
- Robotics
- Humanoid Robots
- Robot Leasing
- Robot Learning
- Training Data
- Teleoperation
- Y Combinator
website: https://www.roboticscenter.ai/
---
