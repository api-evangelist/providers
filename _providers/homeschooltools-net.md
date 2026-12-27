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
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API provided via MCP endpoint
  name: Homeschool Tools API
  slug: homeschool-tools-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/homeschooltools-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/homeschooltools-net/mcp/homeschooltools-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/homeschooltools-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/homeschooltools-net/hosts/homeschooltools-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homeschooltools-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/homeschooltools-net/vendors/homeschooltools-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homeschooltools-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homeschooltools.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homeschooltools.net/privacy
- group: start
  title: ''
  type: Login
  url: https://homeschooltools.net/login
- group: auth
  href: https://artifacts.apis.io/homeschooltools-net/security/homeschooltools-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homeschooltools-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homeschooltools.net/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite MCP endpoint being documented.
  evidence:
  - status: 200
    url: https://homeschooltools.net/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Homeschool Tools helps families find curriculum and resources that fit their unique needs. It offers free, unbiased recommendations powered by AI, allowing parents to browse offerings, compare options, and access tools for homeschooling. The platform aims to simplify the search for educational materials and support homeschooling families in creating personalized learning experiences.
image: https://homeschooltools.net/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at homeschooltools.net.
  name: Homeschool Tools MCP Server
  slug: homeschooltools-net-mcp-yml
modified: '2026-11-11'
name: Homeschool Tools
nav: Providers
network: true
overview: Homeschool Tools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Homeschool, Curriculum, and Artificial Intelligence.
random_paper: 6
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homeschooltools-net/homeschooltools-net-2026-12-08T214916.png
security:
- kind: domain-security
  name: Homeschool Tools Domain Security
  slug: homeschooltools-net-domain-security
  summary_line: TLSv1.3 · HSTS
slug: homeschooltools-net
tags:
- Company
- Education
- Homeschool
- Curriculum
- Artificial Intelligence
- Resources
website: https://homeschooltools.net/
---
