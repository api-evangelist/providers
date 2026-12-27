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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    mcp_server: false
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Irrigreen smart irrigation platform
  name: Irrigreen GraphQL API
  slug: irrigreen-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/irrigreen/llms/irrigreen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/irrigreen-llms.txt
- group: agent
  href: https://artifacts.apis.io/irrigreen/well-known/irrigreen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/irrigreen-well-known.yml
- group: other
  href: https://artifacts.apis.io/irrigreen/hosts/irrigreen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/irrigreen-hosts.yml
- group: other
  href: https://artifacts.apis.io/irrigreen/vendors/irrigreen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/irrigreen-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://irrigreen.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.irrigreen.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://irrigreen.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://irrigreen.com/pages/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IrriGreen
- group: auth
  href: https://artifacts.apis.io/irrigreen/security/irrigreen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irrigreen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://irrigreen.com/
coverage:
  checked: '2026-12-04'
  detail: Full GraphQL introspection requires authentication, only schema name is publicly accessible
  evidence:
  - status: 200
    url: https://irriggreen.com/api/graphql
  reason: auth-required
  state: gated
created: '2026-12-04'
description: Irrigreen provides smart in‑ground sprinkler systems that map your yard and deliver water only where needed, reducing water usage by up to 50 %. Their AI‑driven design tool creates custom irrigation layouts, and the Arc360™ spray technology mimics natural rainfall for better absorption. The system integrates with a mobile app for scheduling, weather‑aware automation, and remote control, offering homeowners significant savings on water bills and maintenance.
image: http://irrigreen.com/cdn/shop/files/irrihreen_house_1200x630_f1ee88c1-b797-41b7-a62c-0257d25e9057.png?v=1746548979&width=2048
layout: provider
modified: '2026-12-04'
name: Irrigreen
nav: Providers
network: true
overview: 'Irrigreen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Irrigation, Water Conservation, Artificial Intelligence, and Home Automation.


  Irrigreen''s developer surface includes support and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irrigreen/irrigreen-2026-12-08T221328.png
security:
- kind: domain-security
  name: Irrigreen Domain Security
  slug: irrigreen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: irrigreen
tags:
- Company
- Smart Irrigation
- Water Conservation
- Artificial Intelligence
- Home Automation
website: https://irrigreen.com/
---
