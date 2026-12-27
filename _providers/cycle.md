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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://cycle.eco/
- group: company
  title: ''
  type: Blog
  url: https://www.cycle.eco/blog
- group: operate
  title: ''
  type: Support
  url: https://odoo.cycle.eco/de/helpdesk/customer-support-17
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cycle.eco/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cycle.eco/t-c
- group: company
  title: ''
  type: About
  url: https://www.cycle.eco/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.cycle.eco/careers
- group: company
  title: ''
  type: Press
  url: https://www.cycle.eco/press
- group: auth
  href: https://artifacts.apis.io/cycle/security/cycle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cycle-domain-security.yml
- group: other
  href: https://artifacts.apis.io/cycle/eligibility/cycle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cycle-eligibility.yml
created: '2026-07-17'
description: CYCLE (operated by CM Invest B.V., Amsterdam) is a European electric-mobility subscription service that provides e-bikes and cargo bikes to professional delivery riders, couriers, and businesses. Its all-inclusive monthly subscriptions bundle maintenance, on-site repairs, bike swaps, GPS tracking, theft protection, and remote motor control across 100+ cities in Germany, Austria, the Netherlands, Belgium, Poland, Italy, and the UK. CYCLE was added to the API Evangelist network as a company profile; the provider publishes a consumer/business marketing and operations site but exposes no public developer API, SDKs, or developer portal at this time.
image: https://cdn.prod.website-files.com/6537d430c3fa07bb5981739f/6537e2ceae04e00980e42876_cycle%20logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cycle.eco over HTTP.
  name: Cycle MCP Server
  slug: cycle
modified: '2026-07-18'
name: Cycle
nav: Providers
network: true
overview: 'Cycle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Micromobility, E-Bikes, Urban Mobility, and Delivery.


  Cycle''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.3
    operational_transparency: 0.0
  previous_composite: 9.9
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
screenshot: https://apis.io/screenshots/cycle/cycle-2026-07-25T211036.png
security:
- kind: domain-security
  name: Cycle Domain Security
  slug: cycle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: cycle
tags:
- Company
- Micromobility
- E-Bikes
- Urban Mobility
- Delivery
- Logistics
- Transportation
- Subscription
- Sustainability
- Fleet Management
website: https://cycle.eco/
---
