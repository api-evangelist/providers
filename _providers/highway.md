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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Carrier Identity platform API as described in the developer documentation.
  name: Highway API
  slug: highway-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/highway/llms/highway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/highway-llms.txt
- group: auth
  href: https://artifacts.apis.io/highway/well-known/highway-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/highway-help-security.txt
- group: agent
  href: https://artifacts.apis.io/highway/well-known/highway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/highway-well-known.yml
- group: other
  href: https://artifacts.apis.io/highway/hosts/highway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/highway-hosts.yml
- group: other
  href: https://artifacts.apis.io/highway/vendors/highway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/highway-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://highway.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.highway.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.highway.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://highway.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://highway.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://highway.com/news
- group: start
  title: ''
  type: Login
  url: https://highway.com/broker/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.highway.com/
- group: auth
  href: https://artifacts.apis.io/highway/security/highway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://highway.com/
coverage:
  checked: '2026-12-03'
  detail: Docs site renders a JavaScript shell and no OpenAPI spec is publicly accessible.
  evidence:
  - status: 200
    url: https://api.highway.com/openapi.json
  - status: 302
    url: https://docs.highway.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Highway provides Carrier Identity® solutions for freight brokers and carriers, offering products such as Load Lock, Trusted Freight Exchange, Know Your Driver, and Lane Intelligence. The platform helps prevent freight fraud, improve compliance, and streamline carrier verification across the transportation industry.
image: https://cdn.prod.website-files.com/62d561c63ac5303b9f85d252/6acf605f02d76efd658bd501_Home_Open%20Graph.webp
layout: provider
modified: '2026-12-03'
name: Highway
nav: Providers
network: true
overview: 'Highway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Freight, Carrier Identity, Compliance, and Fraud Prevention.


  Highway''s developer surface includes support, pricing, documentation, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 20.4
      score: 18.7
      weight: 0.15
    base: 19.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/highway/highway-2026-12-08T214635.png
security:
- kind: domain-security
  name: Highway Domain Security
  slug: highway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: highway
tags:
- Transportation
- Freight
- Carrier Identity
- Compliance
- Fraud Prevention
website: https://highway.com/
---
