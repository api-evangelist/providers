---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The OpenID Connect authorization server behind Troy Medicare's secure provider portal, which contracted providers use for member eligibility verification, claim status and payment history. Its discove
  name: Troy Medicare Provider Portal Identity Service
  slug: troy-medicare-provider-portal-identity
- description: A Troy-Medicare-branded OAuth 2.0 authorization surface at fhir.troymedicare.com, serving an OpenID Connect discovery document and a JWKS anonymously, with a member username/password sign-in page at t
  name: Troy Medicare FHIR Authorization Surface
  slug: troy-medicare-fhir
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/troy-medicare/security/troy-medicare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/troy-medicare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://troymedicare.com
- group: operate
  title: ''
  type: Support
  url: https://troymedicare.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://troymedicare.com/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://troymedicare.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://troymedicare.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://troymedicare.com/sign-up-for-coverage
- group: start
  title: ''
  type: Login
  url: https://selfservice.troymedicare.com
- group: commercial
  title: ''
  type: Pricing
  url: https://troymedicare.com/summary-of-benefits
- group: auth
  title: ''
  type: Compliance
  url: https://troymedicare.com/compliance
- group: agent
  href: https://artifacts.apis.io/troy-medicare/well-known/troy-medicare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/troy-medicare-well-known.yml
- group: auth
  href: https://artifacts.apis.io/troy-medicare/authentication/troy-medicare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/troy-medicare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/troy-medicare/scopes/troy-medicare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/troy-medicare-scopes.yml
- group: design
  href: https://artifacts.apis.io/troy-medicare/conformance/troy-medicare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/troy-medicare-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/troy-medicare/plans/troy-medicare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/troy-medicare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/troy-medicare/rate-limits/troy-medicare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/troy-medicare-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/troy-medicare/llms/troy-medicare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/troy-medicare-llms.txt
- group: commercial
  href: https://artifacts.apis.io/troy-medicare/terms/troy-medicare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/troy-medicare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/troy-medicare/privacy/troy-medicare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/troy-medicare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/troy-medicare/compliance/troy-medicare-compliance.yml
  title: ''
  type: Attestations
  url: compliance/troy-medicare-compliance.yml
- group: other
  href: https://artifacts.apis.io/troy-medicare/eligibility/troy-medicare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/troy-medicare-eligibility.yml
created: '2026-08-30'
description: Troy Medicare, operated by Troy Health, Inc. of Charlotte, North Carolina, is a Medicare Advantage HMO and HMO D-SNP organization serving Medicare-eligible beneficiaries across 35 North Carolina counties under CMS contract H4676. Founded by pharmacists and software engineers, it runs a pharmacy-first chronic disease management model that places community pharmacists at the center of care coordination, supported by its proprietary Troy.AI technology and by local provider partnerships. Troy Medicare publishes no developer program, no API reference and no machine-readable API contract; the only machine-readable surfaces it serves anonymously are two OAuth 2.0 / OpenID Connect authorization servers — one in front of its secure provider portal and one in front of the health plan's FHIR data surface at fhir.troymedicare.com.
image: https://assets.website-files.com/5d8c963eace5c7685e78fa4c/5d8c9c74c9686734be86f7d2_troymedicare-logo.svg
layout: provider
modified: '2026-08-30'
name: Troy Medicare
nav: Providers
network: true
overview: 'Troy Medicare is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Health Insurance, Medicare, Medicare Advantage, Health Plans, and Healthcare.


  Troy Medicare''s developer surface includes support, engineering blog, signup flow, pricing, authentication, and 16 more developer resources.'
plans:
- name: Troy Medicare Plans Pricing
  plan_count: 0
  slug: troy-medicare-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Troy Medicare Rate Limits
  slug: troy-medicare-rate-limits
scopes:
- name: Troy Medicare Scopes
  scope_count: 35
  slug: troy-medicare-scopes
  summary_line: 35 scopes
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 16.6
      score: 27.0
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.44
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 22.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/troy-medicare/troy-medicare-2026-09-02T164317.png
security:
- kind: authentication
  name: Troy Medicare Authentication
  slug: troy-medicare-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Troy Medicare Domain Security
  slug: troy-medicare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: troy-medicare
tags:
- Health Insurance
- Medicare
- Medicare Advantage
- Health Plans
- Healthcare
- Pharmacy
- Care Management
- Insurance
- Identity
website: https://troymedicare.com
---
