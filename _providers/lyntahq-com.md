---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://lyntahq.com
  baseurl_source: declared
  description: The Ask API from Lynta — 1 operation(s) for ask.
  name: Lynta Ask API
  slug: lyntahq-com-ask-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lyntahq-com/plans/lyntahq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lyntahq-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lyntahq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lyntahq-com/data-model/lyntahq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lyntahq-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/lyntahq-com/errors/lyntahq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lyntahq-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/lyntahq-com/llms/lyntahq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyntahq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lyntahq-com/a2a/lyntahq-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lyntahq-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lyntahq-com/mcp/lyntahq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lyntahq-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lyntahq-com/well-known/lyntahq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lyntahq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lyntahq-com/hosts/lyntahq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lyntahq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lyntahq-com/vendors/lyntahq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lyntahq-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lyntahq-com/security/lyntahq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyntahq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lyntahq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lyntahq.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://lyntahq.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://lyntahq.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://lyntahq.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lyntahq.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://lyntahq.com/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lyntahq.com/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Lynta provides a realtime infrastructure platform enabling applications and AI agents to share state, publish live events, and coordinate tasks. The service offers primitives such as State, Channels, and Tasks, allowing developers to build collaborative experiences without altering their backend architecture. It targets software teams building connected client applications, collaborative workflows, and AI-driven agents, emphasizing flexibility, scalability, and ease of integration.
image: https://lyntahq.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at lyntahq.com.
  name: Lynta MCP Server
  slug: lyntahq-com-mcp-yml
modified: '2026-11-17'
name: Lynta
nav: Providers
network: true
overview: 'Lynta publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Ask API. Tagged areas include Real-Time, Infrastructure, Artificial Intelligence, Collaboration, and Developers.


  Lynta''s developer surface includes documentation, API reference, pricing, and 16 more developer resources.'
plans:
- name: Lynta Plans Pricing
  plan_count: 3
  slug: lyntahq-com-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 35.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 50.2
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lyntahq-com/lyntahq-com-2026-12-08T225627.png
security:
- kind: domain-security
  name: Lynta Domain Security
  slug: lyntahq-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: public-search
  slug: lyntahq-com-public-search
  url: https://artifacts.apis.io/lyntahq-com/skills/lyntahq-com-public-search.md
slug: lyntahq-com
tags:
- Real-Time
- Infrastructure
- Artificial Intelligence
- Collaboration
- Developers
website: https://lyntahq.com/
---
