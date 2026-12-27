---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Vidreno provides video hosting and on-demand film publishing services.
  name: Vidreno API
  slug: vidreno-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/vidreno-com/plans/vidreno-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidreno-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/vidreno-com/authentication/vidreno-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidreno-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/vidreno-com/llms/vidreno-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidreno-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vidreno-com/mcp/vidreno-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vidreno-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vidreno-com/well-known/vidreno-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidreno-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vidreno-com/hosts/vidreno-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidreno-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vidreno-com/vendors/vidreno-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vidreno-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://vidreno.com/login
- group: start
  title: ''
  type: SignUp
  url: https://vidreno.com/register
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vidreno.com/
- group: auth
  href: https://artifacts.apis.io/vidreno-com/security/vidreno-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidreno-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidreno.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://vidreno.com/on-demand
- group: commercial
  title: ''
  type: Pricing
  url: https://vidreno.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidreno.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidreno.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://vidreno.com/articles
- group: operate
  title: ''
  type: Contact
  url: https://vidreno.com/contact
coverage:
  checked: '2026-11-28'
  detail: The provider's documentation is HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://vidreno.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Vidreno is an independent film platform that enables creators to publish, host, and monetize their videos. Filmmakers can upload films for free, set pricing for on‑demand purchase or rental, and retain up to 90% of revenue after processing fees. The service offers adaptive streaming up to 8K resolution, video hosting tools, and a marketplace where audiences discover content. Vidreno also provides project collaboration features, advertising options, and a suite of free tools for creators.
image: https://vidreno.com/brand/vidreno-share.png
layout: provider
mcp_servers:
- description: Remote MCP server at vidreno.com requiring OAuth.
  name: Vidreno MCP Server
  slug: vidreno-com-mcp-yml
modified: '2026-11-28'
name: Vidreno
nav: Providers
network: true
overview: 'Vidreno is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Film, Platform, Independent, and Creators.


  Vidreno''s developer surface includes authentication, signup flow, documentation, getting-started guide, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Vidreno Plans Pricing
  plan_count: 4
  slug: vidreno-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 25.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.01
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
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
- kind: authentication
  name: Vidreno Authentication
  slug: vidreno-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vidreno Domain Security
  slug: vidreno-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vidreno-com
tags:
- Video
- Film
- Platform
- Independent
- Creators
website: https://vidreno.com/
---
