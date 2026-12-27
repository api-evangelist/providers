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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Soliton ID's verification services
  name: Soliton ID API
  slug: soliton-id-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/soliton-id/hosts/soliton-id-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soliton-id-hosts.yml
- group: other
  href: https://artifacts.apis.io/soliton-id/vendors/soliton-id-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soliton-id-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://soliton.id/security
- group: auth
  href: https://artifacts.apis.io/soliton-id/security/soliton-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soliton-id-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soliton.id
- group: docs
  title: ''
  type: Documentation
  url: https://soliton.id/docs/integration/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://soliton.id/console/login
- group: start
  title: ''
  type: SignUp
  url: https://soliton.id/console/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soliton.id/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soliton.id/privacy
- group: operate
  title: ''
  type: Support
  url: https://soliton.id/support
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://soliton.id
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Soliton ID provides proof‑of‑human infrastructure APIs that enable developers to verify the presence of a real person using physics‑based liveness detection, document checks, face matching, and risk‑engine analytics. Their platform offers multiple security tiers—Standard, Medium, High—and SDKs for easy integration, helping businesses prevent automated abuse and ensure trustworthy human interaction across web and mobile applications.
image: https://soliton.id/opengraph-image
layout: provider
modified: '2026-11-21'
name: Soliton ID
nav: Providers
network: true
overview: 'Soliton ID is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Verification, Artificial Intelligence, Security, and Liveness.


  Soliton ID''s developer surface includes documentation, signup flow, support, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 17.9
      score: 13.7
      weight: 0.15
    base: 17.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Soliton ID Domain Security
  slug: soliton-id-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soliton-id
tags:
- Company
- Human Verification
- Artificial Intelligence
- Security
- Liveness
website: https://soliton.id
---
