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
    agent_skills: partial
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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Clarity meeting transcription platform
  name: Clarity API
  slug: clarity-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/adoptclarity-com/llms/adoptclarity-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adoptclarity-com-llms.txt
- group: other
  href: https://artifacts.apis.io/adoptclarity-com/a2a/adoptclarity-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adoptclarity-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/adoptclarity-com/mcp/adoptclarity-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adoptclarity-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adoptclarity-com/well-known/adoptclarity-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adoptclarity-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/adoptclarity-com/hosts/adoptclarity-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adoptclarity-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adoptclarity-com/vendors/adoptclarity-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adoptclarity-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.adoptclarity.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.adoptclarity.com/setup/mac-app
- group: docs
  title: ''
  type: APIReference
  url: https://docs.adoptclarity.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/adoptclarity-com/security/adoptclarity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adoptclarity-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adoptclarity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.adoptclarity.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adoptclarity.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.adoptclarity.com/static/terms_of_service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.adoptclarity.com/static/privacy_policy.html
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.adoptclarity.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.adoptclarity.com/.well-known/skills/index.json
created: '2026-10-29'
description: Clarity provides AI‑powered meeting transcription and note‑taking software that captures every detail of conversations, automatically generates follow‑up emails, action items, and insights. The platform integrates with popular CRMs, Slack, and email, offering customizable templates to extract targeted information from calls. Designed for sales, product, fundraising, recruiting, and other teams, Clarity helps users stay engaged during meetings while the AI records and organizes content, ensuring no important point is missed.
image: https://cdn.prod.website-files.com/66142105e0d1a597f45aef05/679abaa3b59ab6a385ccaef0_Clariry%20thumbnail.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.adoptclarity.com.
  name: Clarity MCP Server
  slug: adoptclarity-com-mcp-yml
modified: '2026-10-29'
name: Clarity
nav: Providers
network: true
overview: 'Clarity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Meeting-Transcription, Productivity, and Sales.


  Clarity''s developer surface includes engineering blog, getting-started guide, API reference, documentation, pricing, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.7
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adoptclarity-com/adoptclarity-com-2026-11-03T120320.png
security:
- kind: domain-security
  name: Clarity Domain Security
  slug: adoptclarity-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adoptclarity-com
tags:
- Company
- Artificial Intelligence
- Meeting-Transcription
- Productivity
- Sales
website: https://www.adoptclarity.com/
---
