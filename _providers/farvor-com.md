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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Footalytics provides AI-powered football predictions via a documented API. No machine‑readable OpenAPI/GraphQL/AsyncAPI contract was found; only an MCP endpoint is published.
  name: Footalytics API
  slug: footalytics-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/farvor-com/plans/farvor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farvor-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/farvor-com/llms/farvor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farvor-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/farvor-com/mcp/farvor-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/farvor-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/farvor-com/well-known/farvor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/farvor-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/farvor-com/hosts/farvor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farvor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/farvor-com/vendors/farvor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farvor-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://footalytics.farvor.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://footalytics.farvor.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://footalytics.farvor.com/pricing
- group: start
  title: ''
  type: Login
  url: https://footalytics.farvor.com/login
- group: other
  title: ''
  type: Leadership
  url: https://footalytics.farvor.com/team/pau
- group: auth
  href: https://artifacts.apis.io/farvor-com/security/farvor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farvor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://footalytics.farvor.com
- group: docs
  title: ''
  type: Documentation
  url: https://footalytics.farvor.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://footalytics.farvor.com/api-docs
- group: company
  title: ''
  type: Blog
  url: https://footalytics.farvor.com/blog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://farvor.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://footalytics.farvor.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-21'
  detail: Documentation provides an MCP endpoint but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://footalytics.farvor.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Footalytics provides AI-powered football predictions, tips, and statistical insights. Leveraging machine learning models trained on extensive match data, the platform offers win/draw/loss probabilities, over/under goals forecasts, and correct score estimates for leagues worldwide. Users can access real-time accuracy metrics, pricing plans, and detailed methodology guides. The service aims to enhance fan engagement and support betting decisions with transparent performance tracking.
image: https://footalytics.farvor.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at footalytics.farvor.com requiring an API key.
  name: Footalytics MCP Server
  slug: farvor-com-mcp-yml
modified: '2026-11-21'
name: Footalytics
nav: Providers
network: true
overview: 'Footalytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Football, Predictions, and Sports Analytics.


  Footalytics'' developer surface includes pricing, documentation, API reference, engineering blog, and 14 more developer resources.'
plans:
- name: Footalytics Plans Pricing
  plan_count: 4
  slug: farvor-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 25.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 78.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Footalytics Domain Security
  slug: farvor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: farvor-com
tags:
- Company
- Artificial Intelligence
- Football
- Predictions
- Sports Analytics
- Machine Learning
website: https://footalytics.farvor.com
---
