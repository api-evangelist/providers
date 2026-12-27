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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
  score: 22.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/shearquery-com/plans/shearquery-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shearquery-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/shearquery-com/llms/shearquery-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shearquery-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shearquery-com/mcp/shearquery-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shearquery-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shearquery-com/well-known/shearquery-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shearquery-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shearquery-com/hosts/shearquery-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shearquery-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shearquery-com/vendors/shearquery-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shearquery-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shearquery.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shearquery.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://shearquery.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://shearquery.com/news
- group: start
  title: ''
  type: Login
  url: https://shearquery.com/login
- group: auth
  href: https://artifacts.apis.io/shearquery-com/security/shearquery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shearquery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shearquery.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://shearquery.com/mcp
  - status: 200
    url: https://shearquery.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: ShearQuery is an AI‑powered directory and market‑intelligence platform for the barber, beauty, and wellness industry. It helps businesses search verified barbershops, salons, schools, and supply stores, compare booth rent and licensing exam pass rates, and manage listings. Operated by Inner G Complete Agency, it offers AI solutions, media, gaming, and membership tools for industry professionals.
image: https://shearquery.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at shearquery.com.
  name: ShearQuery MCP Server
  slug: shearquery-com-mcp-yml
modified: '2026-11-24'
name: ShearQuery
nav: Providers
network: true
overview: 'ShearQuery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Barber, Beauty, and Wellness.


  ShearQuery''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: ShearQuery Plans Pricing
  plan_count: 12
  slug: shearquery-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShearQuery Domain Security
  slug: shearquery-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shearquery-com
tags:
- Company
- Artificial Intelligence
- Barber
- Beauty
- Wellness
website: https://shearquery.com/
---
