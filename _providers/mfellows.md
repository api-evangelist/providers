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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://moneyfellows.com
- group: company
  title: ''
  type: About
  url: https://moneyfellows.com/en-us/about-us-page/
- group: company
  title: ''
  type: Blog
  url: https://moneyfellows.com/en-us/3elmelgeib-home/
- group: operate
  title: ''
  type: Support
  url: https://moneyfellows.com/en-us/contact-us-page/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moneyfellows.com/en-us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moneyfellows.com/en-us/privacy-policy
- group: agent
  href: https://artifacts.apis.io/mfellows/well-known/mfellows-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mfellows-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mfellows/authentication/mfellows-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mfellows-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mfellows/scopes/mfellows-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mfellows-scopes.yml
- group: design
  href: https://artifacts.apis.io/mfellows/conformance/mfellows-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mfellows-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mfellows/security/mfellows-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mfellows-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mfellows/llms/mfellows-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mfellows-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mfellows/terms/mfellows-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mfellows-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mfellows/privacy/mfellows-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mfellows-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mfellows/eligibility/mfellows-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mfellows-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mfellows/ai-preferences/mfellows-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mfellows-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mfellows/data-license/mfellows-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mfellows-data-license.yml
created: '2026-07-17'
description: Money Fellows (moneyfellows.com) is an Egyptian fintech that digitizes the traditional rotating savings and credit association (ROSCA, or "gam'eya") into app-based "money circles." Over 8 million users save collectively and access payouts and credit through flexible 6, 10, or 12-month circles, with loan amounts up to 1,200,000 EGP, plus a cashback debit card and goal-based savings. The company is regulated by the Central Bank of Egypt and backed by 500 Global. Money Fellows is a consumer (B2C) mobile-first product and publishes no public developer API, SDKs, or developer portal; the only machine-discoverable surface on the domain is the Umbraco CMS OpenID Connect / OAuth 2.0 member-auth server that backs the marketing website. This profile was surfaced as a 500 Global portfolio lead and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mfellows.png
layout: provider
modified: '2026-07-20'
name: MFellows
nav: Providers
network: true
overview: 'MFellows is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Savings, and Lending.


  MFellows'' developer surface includes engineering blog, support, authentication, and 14 more developer resources.'
random_paper: 33
scopes:
- name: MFellows Scopes
  scope_count: 2
  slug: mfellows-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.4
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 17.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mfellows/mfellows-2026-08-07T172807.png
security:
- kind: authentication
  name: MFellows Authentication
  slug: mfellows-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: MFellows Domain Security
  slug: mfellows-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mfellows
tags:
- Company
- Fintech
- Financial Services
- Savings
- Lending
- ROSCA
- Payments
- Egypt
- Mobile
- Consumer Finance
website: https://moneyfellows.com
---
