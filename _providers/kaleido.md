---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API Reference for Kaleido's blockchain platform
  name: Kaleido API
  slug: kaleido-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kaleido/plans/kaleido-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaleido-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/kaleido/authentication/kaleido-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaleido-authentication.yml
- group: agent
  href: https://artifacts.apis.io/kaleido/llms/kaleido-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaleido-llms.txt
- group: agent
  href: https://artifacts.apis.io/kaleido/well-known/kaleido-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaleido-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaleido/hosts/kaleido-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaleido-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaleido/vendors/kaleido-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaleido-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaleido.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.kaleido.io/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kaleido.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaleido.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kaleido.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.kaleido.io/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.kaleido.io/team/ray-chen
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kaleido.io/
- group: auth
  href: https://artifacts.apis.io/kaleido/security/kaleido-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaleido-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kaleido.io/
coverage:
  checked: '2026-12-05'
  detail: API reference page requires authentication via OIDC redirect, no public spec available.
  evidence:
  - status: 200
    url: https://api.kaleido.io/
  reason: auth-required
  state: gated
created: '2026-12-04'
description: Kaleido provides an enterprise blockchain, tokenization, and digital asset platform enabling businesses to create, manage, and secure digital assets throughout their lifecycle. Offering services such as tokenization, custody, digital cash hub, and API-driven blockchain infrastructure, Kaleido serves financial institutions, enterprises, and developers with tools like FireFly, Interop Hub, and a comprehensive API reference for building and integrating blockchain solutions.
image: https://cdn.prod.website-files.com/5dfc18aeef0cf9644ab5ccca/62a0fa17703635ba0274bb91_Kaleido_Sharing_Image.png
layout: provider
modified: '2026-12-04'
name: Kaleido
nav: Providers
network: true
overview: 'Kaleido is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Tokenization, Digital Assets, Enterprise, and API Platform.


  Kaleido''s developer surface includes authentication, support, pricing, documentation, and 12 more developer resources.'
plans:
- name: Kaleido Plans Pricing
  plan_count: 4
  slug: kaleido-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/kaleido/kaleido-2026-12-08T222341.png
security:
- kind: authentication
  name: Kaleido Authentication
  slug: kaleido-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kaleido Domain Security
  slug: kaleido-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kaleido
tags:
- Blockchain
- Tokenization
- Digital Assets
- Enterprise
- API Platform
website: https://www.kaleido.io/
---
