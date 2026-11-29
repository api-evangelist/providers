---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Telebase provides a SIM swap detection API that returns SWAPPED, NO_SWAP, or UNKNOWN along with carrier, country, and number type information.
  name: SIM Swap API
  slug: sim-swap-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/telebase-io/rate-limits/telebase-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telebase-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/telebase-io/plans/telebase-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telebase-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/telebase-io/authentication/telebase-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telebase-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/telebase-io/conformance/telebase-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telebase-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/telebase-io/llms/telebase-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telebase-io-llms.txt
- group: other
  href: https://artifacts.apis.io/telebase-io/hosts/telebase-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telebase-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/telebase-io/vendors/telebase-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/telebase-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/telebase-io/security/telebase-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telebase-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://telebase.io
- group: docs
  title: ''
  type: Documentation
  url: https://telebase.io/sim-swap-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.telebase.io/login
- group: docs
  title: ''
  type: APIReference
  url: https://telebase.io/sim-swap-api
- group: start
  title: ''
  type: GettingStarted
  url: https://telebase.io/quickstart-first-lookup
- group: commercial
  title: ''
  type: Pricing
  url: https://telebase.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.telebase.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://telebase.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://telebase.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://telebase.io/contact-us
coverage:
  checked: '2026-11-26'
  detail: Provider documentation describes the SIM swap API but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://telebase.io/sim-swap-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Telebase provides a SIM swap detection API that enables fraud teams, KYC platforms, neobanks, identity providers, and crypto exchanges to instantly check whether a phone number has been involved in a recent SIM swap. By calling a single endpoint, customers receive a clear answer—SWAPPED, NO_SWAP, or UNKNOWN—along with carrier, country, and number type information. The service is priced per lookup, with no subscription fees, and includes sandbox access for testing. Telebase aims to help businesses prevent account takeover attacks by surfacing SIM swap signals in real time, improving security and reducing fraud risk.
image: https://telebase.io/og-image-v3.png
layout: provider
modified: '2026-11-26'
name: Telebase
nav: Providers
network: true
overview: 'Telebase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SIM Swap, Fraud Prevention, Identity Verification, KYC, and Neobanks.


  Telebase''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 11 more developer resources.'
plans:
- name: Telebase Plans Pricing
  plan_count: 1
  slug: telebase-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Telebase Rate Limits
  slug: telebase-io-rate-limits
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 20.4
      score: 15.0
      weight: 0.15
    base: 32.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 48.0
    catalog_earned_first_party: 16.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 54.8
    discoverability: 64.3
    operational_transparency: 19.0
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Telebase Authentication
  slug: telebase-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Telebase Domain Security
  slug: telebase-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: telebase-io
tags:
- SIM Swap
- Fraud Prevention
- Identity Verification
- KYC
- Neobanks
- Crypto Exchanges
- AI Agents
website: https://telebase.io
---
