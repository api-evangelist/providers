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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bureau provides AI‑powered real‑time fraud prevention and identity decisioning platform.
  name: Bureau API
  slug: bureau-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bureau/vendors/bureau-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bureau-vendors.yml
- group: design
  href: https://artifacts.apis.io/bureau/conformance/bureau-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bureau-conformance.yml
- group: other
  href: https://artifacts.apis.io/bureau/hosts/bureau-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bureau-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bureau.id/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.bureau.id/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bureau.id/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://bureau.id/solutions/onboarding
- group: auth
  href: https://artifacts.apis.io/bureau/security/bureau-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bureau-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bureau.id
- group: docs
  title: ''
  type: Documentation
  url: https://bureau.id/resources/blog
- group: company
  title: ''
  type: Blog
  url: https://bureau.id/resources/blog
- group: operate
  title: ''
  type: Contact
  url: https://bureau.id/contact-us
- group: commercial
  href: https://artifacts.apis.io/bureau/terms/bureau-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bureau-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bureau/privacy/bureau-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bureau-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bureau/eligibility/bureau-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bureau-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bureau/ai-preferences/bureau-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bureau-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bureau/data-license/bureau-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bureau-data-license.yml
coverage:
  checked: '2026-10-06'
  detail: Docs redirect to a login page at accounts.prism.bureau.id requiring authentication.
  evidence:
  - status: 302
    url: https://docs.bureau.id
  reason: partner-login
  state: gated
created: '2026-10-06'
description: Bureau provides AI‑powered real‑time fraud prevention and identity decisioning platform. It unifies risk data across the customer lifecycle, offering KYC, KYB, AML compliance, credit underwriting, and fraud detection for fintech, e‑commerce, and other digital businesses. The service combines device, behavior, identity, network, and transaction signals to deliver instant decisions across onboarding, authentication, and payments.
image: https://framerusercontent.com/images/KO6tYrHXwBCv8FqbOHdVaMMpXsY.png
layout: provider
modified: '2026-10-06'
name: Bureau
nav: Providers
network: true
overview: 'Bureau is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fraud Prevention, Identity Verification, KYC, AML, and Fintech.


  Bureau''s developer surface includes support, getting-started guide, documentation, engineering blog, and 13 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 19.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.73
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 19.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bureau/bureau-2026-11-03T122759.png
security:
- kind: domain-security
  name: Bureau Domain Security
  slug: bureau-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bureau
tags:
- Fraud Prevention
- Identity Verification
- KYC
- AML
- Fintech
website: https://bureau.id
---
