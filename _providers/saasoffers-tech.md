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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SaaSOffers provides an API at https://saasoffers.tech/api offering deal search and category listing.
  name: SaaSOffers API
  slug: saasoffers-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/saasoffers-tech/plans/saasoffers-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saasoffers-tech-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/saasoffers-tech/llms/saasoffers-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saasoffers-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/saasoffers-tech/mcp/saasoffers-tech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saasoffers-tech-mcp.yml
- group: other
  href: https://artifacts.apis.io/saasoffers-tech/hosts/saasoffers-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saasoffers-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/saasoffers-tech/vendors/saasoffers-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saasoffers-tech-vendors.yml
- group: auth
  href: https://artifacts.apis.io/saasoffers-tech/security/saasoffers-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saasoffers-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saasoffers.tech/
- group: company
  title: ''
  type: Blog
  url: https://saasoffers.tech/blog
- group: start
  title: ''
  type: Login
  url: https://saasoffers.tech/login
- group: commercial
  title: ''
  type: Pricing
  url: https://saasoffers.tech/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saasoffers.tech/privacy
- group: start
  title: ''
  type: SignUp
  url: https://saasoffers.tech/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saasoffers.tech/terms
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found; only MCP endpoint returned 405 on GET.
  evidence:
  - status: 405
    url: https://saasoffers.tech/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: SaaSOffers provides startups with exclusive SaaS deals and credits, aggregating over $500,000 in offers from providers like AWS, Notion, and Deel. The platform curates hand‑checked tools each month, offering a centralized hub for startup credit programs and discounts, aiming to reduce costs and accelerate growth for early‑stage companies.
image: https://saasoffers.tech/opengraph-image?cdaf8d7a51489bd7
layout: provider
mcp_servers:
- description: Remote MCP server at saasoffers.tech.
  name: SaaSOffers MCP Server
  slug: saasoffers-tech-mcp-yml
modified: '2026-11-23'
name: SaaSOffers
nav: Providers
network: true
overview: 'SaaSOffers is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Startups, Credit, and Deals.


  SaaSOffers'' developer surface includes engineering blog, pricing, signup flow, and 10 more developer resources.'
plans:
- name: SaaSOffers Plans Pricing
  plan_count: 3
  slug: saasoffers-tech-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SaaSOffers Domain Security
  slug: saasoffers-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saasoffers-tech
tags:
- Company
- Software-as-a-Service
- Startups
- Credit
- Deals
website: https://saasoffers.tech/
---
