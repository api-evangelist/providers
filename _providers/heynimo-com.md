---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at https://heynimo.com/docs
  name: nimo API
  slug: nimo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/heynimo-com/plans/heynimo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heynimo-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/heynimo-com/authentication/heynimo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heynimo-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/heynimo-com/llms/heynimo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heynimo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/heynimo-com/a2a/heynimo-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/heynimo-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/heynimo-com/well-known/heynimo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heynimo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/heynimo-com/hosts/heynimo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heynimo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/heynimo-com/vendors/heynimo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heynimo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heynimo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heynimo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://heynimo.com/plans
- group: operate
  title: ''
  type: ChangeLog
  url: https://heynimo.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://heynimo.com/docs
- group: auth
  href: https://artifacts.apis.io/heynimo-com/security/heynimo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heynimo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heynimo.com/
coverage:
  checked: '2026-11-11'
  detail: Provider docs at https://heynimo.com/docs are public HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 404
    url: https://api.heynimo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: 'heynimo-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://heynimo.com/images/nimo-social-card-ec059523.jpg
layout: provider
modified: '2026-11-11'
name: nimo
nav: Providers
network: true
overview: 'nimo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Website Performance, speed monitoring, performance alerts, and Site Audits.


  nimo''s developer surface includes authentication, pricing, changelog, getting-started guide, and 10 more developer resources.'
plans:
- name: nimo Plans Pricing
  plan_count: 2
  slug: heynimo-com-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 20.8
  provenance: null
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
screenshot: https://apis.io/screenshots/heynimo-com/heynimo-com-2026-12-08T214530.png
security:
- kind: authentication
  name: nimo Authentication
  slug: heynimo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: nimo Domain Security
  slug: heynimo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heynimo-com
tags:
- Website Performance
- speed monitoring
- performance alerts
- Site Audits
website: https://heynimo.com/
---
