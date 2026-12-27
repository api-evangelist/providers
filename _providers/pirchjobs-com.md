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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pirchjobs-com/plans/pirchjobs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pirchjobs-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pirchjobs-com/llms/pirchjobs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pirchjobs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pirchjobs-com/mcp/pirchjobs-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pirchjobs-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/pirchjobs-com/hosts/pirchjobs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pirchjobs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pirchjobs-com/vendors/pirchjobs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pirchjobs-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://pirchjobs.com/roles/registered-nurse.html
- group: auth
  href: https://artifacts.apis.io/pirchjobs-com/security/pirchjobs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pirchjobs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pirchjobs.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://pirchjobs.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://pirchjobs.com/support
- group: company
  title: ''
  type: Blog
  url: https://pirchjobs.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pirchjobs.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pirchjobs.com/terms
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite public documentation pages.
  evidence:
  - status: 200
    url: https://pirchjobs.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pirch is an AI-powered job hunting platform that helps users find personalized job listings by analyzing their experience, preferences, and voice. It aggregates job feeds, provides curated shortlists, and generates cover letters and application answers in the user’s own style. The service offers a free introductory hunt and various paid hunt packs or a subscription for ongoing job monitoring, aiming to reduce spam and improve match quality.
image: https://pirchjobs.com/assets/video-thumb.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at pirchjobs.com.
  name: pirch MCP Server
  slug: pirchjobs-com-mcp-yml
modified: '2026-11-21'
name: pirch
nav: Providers
network: true
overview: 'pirch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Job Search, Recruiting, Careers, and Platform.


  pirch''s developer surface includes signup flow, pricing, support, engineering blog, and 9 more developer resources.'
plans:
- name: pirch Plans Pricing
  plan_count: 5
  slug: pirchjobs-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 19.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.81
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: pirch Domain Security
  slug: pirchjobs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pirchjobs-com
tags:
- Artificial Intelligence
- Job Search
- Recruiting
- Careers
- Platform
website: https://pirchjobs.com/
---
