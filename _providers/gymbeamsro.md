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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint providing query capabilities for GymBeam data.
  name: GymBeam GraphQL API
  slug: gymbeam-graphql-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/gymbeamsro/llms/gymbeamsro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gymbeamsro-llms.txt
- group: other
  href: https://artifacts.apis.io/gymbeamsro/a2a/gymbeamsro-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gymbeamsro-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gymbeamsro/mcp/gymbeamsro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gymbeamsro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gymbeamsro/well-known/gymbeamsro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gymbeamsro-well-known.yml
- group: other
  href: https://artifacts.apis.io/gymbeamsro/hosts/gymbeamsro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gymbeamsro-hosts.yml
- group: other
  href: https://artifacts.apis.io/gymbeamsro/vendors/gymbeamsro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gymbeamsro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gymbeamsro/security/gymbeamsro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gymbeamsro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gymbeam.com
coverage:
  checked: '2026-12-03'
  detail: Gymbeamsro appears only as a listing on equityzen.com with no own website or API documentation.
  evidence:
  - status: 403
    url: https://equityzen.com/company/gymbeamsro
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: GymBeam is an online retailer specializing in sports nutrition, supplements, and fitness-related products. The site offers a wide range of items including protein powders, creatine, pre‑workout formulas, omega‑3 fatty acids, and other health‑focused nutrition supplements. In addition to nutritional products, GymBeam provides sportswear, accessories, and various fitness food items. The company operates an e‑commerce platform with gift cards, a customer account system, and a checkout process, targeting health‑conscious consumers seeking performance‑enhancing supplements and related gear.
layout: provider
mcp_servers:
- description: Remote MCP server at gymbeam.com.
  name: Gymbeamsro MCP Server
  slug: gymbeamsro-mcp-yml
modified: '2026-12-02'
name: Gymbeamsro
nav: Providers
network: true
overview: Gymbeamsro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Supplements, E-Commerce, and Health.
random_paper: 38
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 8.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.7
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gymbeamsro/gymbeamsro-2026-12-08T213644.png
security:
- kind: domain-security
  name: Gymbeamsro Domain Security
  slug: gymbeamsro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gymbeamsro
tags:
- Company
- Fitness
- Supplements
- E-Commerce
- Health
website: https://gymbeam.com
---
