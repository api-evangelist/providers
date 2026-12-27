---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Tilled, providing payment and financial services.
  name: Tilled API
  slug: tilled-api
artifact_total: 4
asyncapis:
- description: ''
  name: Tilled Webhooks
  slug: tilled-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/tilled/plans/tilled-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tilled-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tilled/asyncapi/tilled-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tilled-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tilled/conformance/tilled-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tilled-conformance.yml
- group: other
  href: https://artifacts.apis.io/tilled/hosts/tilled-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tilled-hosts.yml
- group: other
  href: https://artifacts.apis.io/tilled/vendors/tilled-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tilled-vendors.yml
- group: build
  href: https://artifacts.apis.io/tilled/packages/tilled-packages.yml
  title: ''
  type: SDKs
  url: packages/tilled-packages.yml
- group: build
  href: https://artifacts.apis.io/tilled/packages/tilled-packages.yml
  title: ''
  type: Packages
  url: packages/tilled-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tilled.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tilled.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tilled.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.tilled.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gettilled
- group: company
  title: ''
  type: Blog
  url: https://www.tilled.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tilled.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tilled.com/docs/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tilled.com/
- group: auth
  href: https://artifacts.apis.io/tilled/security/tilled-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tilled-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tilled.com/
coverage:
  checked: '2026-12-23'
  detail: Docs are publicly reachable but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec was found despite probing known locations.
  evidence:
  - status: 403
    url: https://api.tilled.com/openapi.json
  - status: 403
    url: https://api.tilled.com/swagger.json
  - status: 403
    url: https://api.tilled.com/api-docs
  - status: 500
    url: https://docs.tilled.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: 'Tilled is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-23'
name: Tilled
nav: Providers
network: true
overview: 'Tilled is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Embedded Payments, PayFac-as-a-Service, and White Label.


  The Tilled catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Tilled''s developer surface includes pricing, engineering blog, API reference, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: Tilled Plans Pricing
  plan_count: 3
  slug: tilled-plans-pricing
random_paper: 38
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 19.5
      score: 17.5
      weight: 0.15
    base: 35.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 37.5
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tilled Domain Security
  slug: tilled-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tilled
tags:
- Payments
- Embedded Payments
- PayFac-as-a-Service
- White Label
website: https://www.tilled.com/
---
