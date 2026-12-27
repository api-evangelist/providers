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
  band: human-only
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI Platform provides AI model deployment, monitoring, and management services.
  name: AI Platform
  slug: ai-platform
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bespinglobal.com/newsroom/news-pr-plan-7layertotal-260813/
- group: commercial
  href: https://artifacts.apis.io/bespinglobal/plans/bespinglobal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bespinglobal-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bespinglobal/mcp/bespinglobal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bespinglobal-mcp.yml
- group: other
  href: https://artifacts.apis.io/bespinglobal/hosts/bespinglobal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bespinglobal-hosts.yml
- group: other
  href: https://artifacts.apis.io/bespinglobal/vendors/bespinglobal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bespinglobal-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://blog.bespinglobal.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.bespinglobal.com/category/newsroom/
- group: auth
  href: https://artifacts.apis.io/bespinglobal/security/bespinglobal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bespinglobal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bespinglobal.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bespinglobal.com/helpnow
- group: company
  title: ''
  type: Blog
  url: https://www.bespinglobal.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bespinglobal.com/helpnow
- group: operate
  title: ''
  type: Support
  url: https://www.bespinglobal.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bespinglobal.com/privacy
- group: other
  href: https://artifacts.apis.io/bespinglobal/privacy/bespinglobal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bespinglobal-privacy-policy.yml
coverage:
  checked: '2026-09-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's API or documentation sites.
  evidence:
  - status: 0
    url: https://api.bespinglobal.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Bespinglobal (베스핀글로벌) is a global AI‑enabled cloud services and consulting company offering end‑to‑end AI platforms, data‑ops, cloud infrastructure, and managed services. It helps enterprises accelerate AI adoption, optimize cloud operations, and modernize digital workflows through its AI Platform, DataOps, Cloud MSP, and automation solutions.
image: https://img.bespinglobal.com/wp-content/uploads/2026/04/bespinglobal_og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at support.bespinglobal.com requiring OAuth.
  name: Bespinglobal MCP Server
  slug: bespinglobal-mcp-yml
modified: '2026-09-27'
name: Bespinglobal
nav: Providers
network: true
overview: 'Bespinglobal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Artificial Intelligence, Consulting, Services, and Global.


  Bespinglobal''s developer surface includes pricing, documentation, engineering blog, getting-started guide, support, and 10 more developer resources.'
plans:
- name: Bespinglobal Plans Pricing
  plan_count: 1
  slug: bespinglobal-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 61.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 19.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bespinglobal/bespinglobal-2026-10-11T101954.png
security:
- kind: domain-security
  name: Bespinglobal Domain Security
  slug: bespinglobal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bespinglobal
tags:
- Cloud
- Artificial Intelligence
- Consulting
- Services
- Global
website: https://www.bespinglobal.com
---
