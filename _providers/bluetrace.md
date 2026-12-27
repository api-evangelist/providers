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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.blue-trace.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/bluetrace/well-known/bluetrace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluetrace-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluetrace/hosts/bluetrace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluetrace-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluetrace/vendors/bluetrace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluetrace-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blue-trace.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blue-trace.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.blue-trace.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://help.blue-trace.com/knowledge/how-do-i-setup-quantities-for-my-items
- group: auth
  href: https://artifacts.apis.io/bluetrace/security/bluetrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluetrace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blue-trace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.blue-trace.com/knowledge
- group: company
  title: ''
  type: Blog
  url: https://blog.blue-trace.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blue-trace.com/get-a-demo
- group: start
  title: ''
  type: SignUp
  url: https://app.blue-trace.com/login
- group: commercial
  href: https://artifacts.apis.io/bluetrace/terms/bluetrace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluetrace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluetrace/privacy/bluetrace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluetrace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluetrace/eligibility/bluetrace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluetrace-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bluetrace/data-license/bluetrace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluetrace-data-license.yml
coverage:
  checked: '2026-09-29'
  detail: Documentation is provided as HTML pages without any machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://help.blue-trace.com/knowledge
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-29'
description: BlueTrace provides a cloud‑based platform that streamlines seafood supply‑chain operations, offering tools for inventory management, order processing, pricing, traceability, and compliance. Their solution connects distributors, processors, and retailers, enabling real‑time data sharing, automated invoicing, and analytics to improve efficiency and sustainability across the seafood industry.
image: https://www.blue-trace.com/hubfs/162bb25f-5940-435d-9eb5-af8db4339105%202.jpg
layout: provider
modified: '2026-10-06'
name: BlueTrace
nav: Providers
network: true
overview: 'BlueTrace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Seafood, Supply Chain, Software-as-a-Service, and Traceability.


  BlueTrace''s developer surface includes getting-started guide, documentation, engineering blog, pricing, signup flow, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluetrace/bluetrace-2026-10-11T102513.png
security:
- kind: domain-security
  name: BlueTrace Domain Security
  slug: bluetrace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluetrace
tags:
- Company
- Seafood
- Supply Chain
- Software-as-a-Service
- Traceability
website: https://www.blue-trace.com/
---
