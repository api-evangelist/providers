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
api_count: 1
apis:
- description: API reference for The QR Code service.
  name: QR Code API
  slug: qr-code-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/theqrcode-io/hosts/theqrcode-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theqrcode-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theqrcode.io/terms
- group: operate
  title: ''
  type: Support
  url: https://theqrcode.io/help
- group: start
  title: ''
  type: SignUp
  url: https://theqrcode.io/auth/signup
- group: start
  title: ''
  type: Sandbox
  url: https://theqrcode.io/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theqrcode.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://theqrcode.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://theqrcode.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.theqrcode.io/
- group: docs
  title: ''
  type: APIReference
  url: https://theqrcode.io/api
- group: auth
  href: https://artifacts.apis.io/theqrcode-io/security/theqrcode-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theqrcode-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theqrcode.io/
- group: commercial
  href: https://artifacts.apis.io/theqrcode-io/terms/theqrcode-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/theqrcode-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/theqrcode-io/privacy/theqrcode-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/theqrcode-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/theqrcode-io/eligibility/theqrcode-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/theqrcode-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/theqrcode-io/data-license/theqrcode-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/theqrcode-io-data-license.yml
created: '2026-10-31'
description: 'theqrcode-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://theqrcode.io/og
layout: provider
modified: '2026-10-31'
name: theqrcode-io
nav: Providers
network: true
overview: 'theqrcode-io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  theqrcode-io''s developer surface includes support, signup flow, sandbox, pricing, engineering blog, documentation, API reference, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance: null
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
screenshot: https://apis.io/screenshots/theqrcode-io/theqrcode-io-2026-11-03T144631.png
security:
- kind: domain-security
  name: theqrcode-io Domain Security
  slug: theqrcode-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: theqrcode-io
tags:
- Company
website: https://theqrcode.io/
---
