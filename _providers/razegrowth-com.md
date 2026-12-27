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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Raze provides a developer portal at https://razegrowth.com/guides with guides and resources, but no public machine‑readable API contract was found.
  name: Raze API
  slug: raze-api
artifact_total: 3
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://razegrowth.com/tools/privacy-first-analytics-comparison
- group: agent
  href: https://artifacts.apis.io/razegrowth-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/razegrowth-com/llms/razegrowth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/razegrowth-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/razegrowth-com/mcp/razegrowth-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/razegrowth-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/razegrowth-com/hosts/razegrowth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/razegrowth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/razegrowth-com/vendors/razegrowth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/razegrowth-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://razegrowth.com/guides
- group: company
  title: ''
  type: Blog
  url: https://razegrowth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/razegrowth
- group: auth
  href: https://artifacts.apis.io/razegrowth-com/security/razegrowth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/razegrowth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://razegrowth.com/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL contract was found.
  evidence:
  - status: 0
    url: https://api.razegrowth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Raze is a brand and web studio that combines design and engineering to create human‑focused digital experiences. Their services include branding, web design, AI‑search readiness, and conversion‑optimized development. The company emphasizes a collaborative approach where designers and engineers work together without handoffs, delivering integrated solutions for startups and SaaS businesses. Raze showcases case studies, client testimonials, and a portfolio of projects, positioning itself as a partner that bridges creative vision with technical execution.
image: https://razegrowth.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at razegrowth.com.
  name: Raze MCP Server
  slug: razegrowth-com-mcp-yml
modified: '2026-11-22'
name: Raze
nav: Providers
network: true
overview: 'Raze is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Brands, Web Design, Software-as-a-Service, Startups, and Embedded Partner.


  Raze''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 12.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 4.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raze Domain Security
  slug: razegrowth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: razegrowth-com
tags:
- Brands
- Web Design
- Software-as-a-Service
- Startups
- Embedded Partner
- AI Search Visibility
website: https://razegrowth.com/
---
