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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/freewill/security/freewill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freewill-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freewill/security/freewill-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/freewill-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/freewill/security/freewill-trust-center.yml
  title: ''
  type: Compliance
  url: security/freewill-trust-center.yml
- group: operate
  title: ''
  type: Support
  url: https://help.freewill.com/
- group: start
  title: ''
  type: Login
  url: https://app.freewill.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.freewill.com/will
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freewill.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freewill.com/legal/privacy
- group: company
  title: ''
  type: Website
  url: https://www.freewill.com/
- group: commercial
  href: https://artifacts.apis.io/freewill/terms/freewill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freewill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freewill/privacy/freewill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freewill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freewill/compliance/freewill-compliance.yml
  title: ''
  type: Attestations
  url: compliance/freewill-compliance.yml
- group: other
  href: https://artifacts.apis.io/freewill/eligibility/freewill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freewill-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/freewill/data-license/freewill-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freewill-data-license.yml
created: '2026-07-17'
description: 'FreeWill is an online estate-planning platform that lets people create legal documents for free, including last wills, revocable living trusts (California only), advance healthcare directives, financial powers of attorney, and beneficiary designations, through a guided questionnaire. It runs a dual model: individuals use the tools at no cost, while more than 2,400 nonprofit organizations partner with FreeWill for planned-giving and legacy-gift features. Related surfaces include the Estately advisor platform and a Nonprofit Solutions offering. FreeWill was surfaced as a portfolio company of iconiq-capital and qed-investors. Enrichment found no public developer portal, OpenAPI, SDK, or API documentation — this profile is a consumer/nonprofit company record, not an API producer, with security and legal properties captured from the public site.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freewill.png
layout: provider
modified: '2026-07-19'
name: FreeWill
nav: Providers
network: true
overview: 'FreeWill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Estate Planning, Wills, and Non-Profit.


  FreeWill''s developer surface includes support, signup flow, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freewill/freewill-2026-07-25T215148.png
security:
- kind: domain-security
  name: FreeWill Domain Security
  slug: freewill-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: FreeWill Trust Center
  slug: freewill-trust-center
  summary_line: SOC 2 Type II
slug: freewill
tags:
- Company
- Fintech
- Estate Planning
- Wills
- Non-Profit
- Planned Giving
- Legal Tech
website: https://www.freewill.com/
---
