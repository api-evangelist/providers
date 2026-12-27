---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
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
    auth_clarity: bearer
    cli: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Title Risk Analysis API
  name: Curagent API
  slug: curagent-api
- description: 'curagent-io API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: curagent-io API
  slug: curagent-io-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/curagent-io/plans/curagent-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curagent-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/curagent-io/rules/curagent-io-rules.yml
  title: ''
  type: Spectral
  url: rules/curagent-io-rules.yml
- group: design
  href: https://artifacts.apis.io/curagent-io/vocabulary/curagent-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/curagent-io-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/curagent-io/authentication/curagent-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curagent-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/curagent-io/conformance/curagent-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curagent-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/curagent-io/hosts/curagent-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curagent-io-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://curagent.io/Identity/Account/Login
- group: auth
  href: https://artifacts.apis.io/curagent-io/security/curagent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curagent-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curagent.io/
- group: docs
  title: ''
  type: Documentation
  url: https://curagent.io/#docs
- group: docs
  title: ''
  type: APIReference
  url: https://curagent.io/#docs
- group: commercial
  title: ''
  type: Pricing
  url: https://curagent.io/#pricing
- group: operate
  title: ''
  type: Support
  url: mailto:kyle@curagent.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.termsfeed.com/live/d0a757d0-f16a-4978-9aa0-d9a80e0ecbdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.termsfeed.com/live/aa0438ad-ef89-49a1-b7f4-4569e5cf2c84
- group: commercial
  href: https://artifacts.apis.io/curagent-io/terms/curagent-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curagent-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curagent-io/privacy/curagent-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curagent-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curagent-io/eligibility/curagent-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curagent-io-eligibility.yml
coverage:
  checked: '2026-10-30'
  detail: Developers page provides human‑readable API reference but no OpenAPI or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://curagent.io/developers.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Curagent provides a Title Risk Analysis API that processes real estate closing packages such as deeds, title commitments, HOA estoppels, and other related documents. By uploading a package, users receive a detailed risk report highlighting missing conditions, exceptions, and guidance to resolve issues. The service targets title companies, real‑estate attorneys, and lenders needing fast, automated title risk assessment. It parses schedules, extracts requirements, flags expired letters, unpaid mortgages, and ensures cross‑document consistency of seller names, parcel IDs, and legal descriptions. A free tier offers three analyses with no setup.
image: https://curagent.io/curagent-icon-64.png
layout: provider
modified: '2026-10-30'
name: curagent-io
nav: Providers
network: true
overview: 'curagent-io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Title, Risk Analysis, Document Processing, and Company.


  The curagent-io catalog on APIs.io includes 1 Spectral governance ruleset.


  curagent-io''s developer surface includes authentication, documentation, API reference, pricing, support, and 13 more developer resources.'
plans:
- name: curagent-io Plans Pricing
  plan_count: 3
  slug: curagent-io-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: curagent-io API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: curagent-io-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 29.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.39
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 24.4
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curagent-io/curagent-io-2026-11-03T125816.png
security:
- kind: authentication
  name: curagent-io Authentication
  slug: curagent-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: curagent-io Domain Security
  slug: curagent-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: curagent-io
tags:
- Real Estate
- Title
- Risk Analysis
- Document Processing
- Company
website: https://curagent.io/
---
