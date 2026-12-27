---
access_model:
  confidence: medium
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/manospay-com/plans/manospay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manospay-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/manospay-com/changelog/manospay-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/manospay-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/manospay-com/authentication/manospay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/manospay-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/manospay-com/llms/manospay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manospay-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/manospay-com/well-known/manospay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manospay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/manospay-com/hosts/manospay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manospay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/manospay-com/vendors/manospay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manospay-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://manospay.com/en/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://manospay.com/en/ai
- group: auth
  href: https://artifacts.apis.io/manospay-com/security/manospay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manospay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manospay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://manospay.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://manospay.com/en/pricing
- group: operate
  title: ''
  type: Support
  url: https://manospay.com/en/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manospay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manospay.com/privacy
coverage:
  checked: '2026-11-17'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://manospay.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: ManosPay, operating as LoopTwentyOne LLC, provides an AI‑driven reception and invoicing platform for home‑service contractors. The service offers proposal creation, invoicing, payment collection via Zelle, Stripe, Apple Pay, and automated reminders, plus an AI receptionist that transcribes calls and books appointments. Plans range from a free tier with limited proposals to paid tiers with AI features and multi‑company support.
image: https://manospay.com/og-image.png
layout: provider
modified: '2026-11-17'
name: ManosPay
nav: Providers
network: true
overview: 'ManosPay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Invoicing, Home Services, Software-as-a-Service, and Payments.


  ManosPay''s developer surface includes changelog, authentication, getting-started guide, documentation, pricing, support, and 10 more developer resources.'
plans:
- name: ManosPay Plans Pricing
  plan_count: 4
  slug: manospay-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.92
      facet: regulatory
      mean: 19.5
      score: 6.7
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manospay-com/manospay-com-2026-12-08T225941.png
security:
- kind: authentication
  name: ManosPay Authentication
  slug: manospay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ManosPay Domain Security
  slug: manospay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manospay-com
tags:
- Artificial Intelligence
- Invoicing
- Home Services
- Software-as-a-Service
- Payments
website: https://manospay.com/
---
