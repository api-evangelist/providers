---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Broker-facing commercial small business API announced by Wawanesa on 2022-03-30, built with HUB International and described by Wawanesa as "fully aligned with CSIO data standards". Per the company ann
  name: Wawanesa Commercial Small Business API
  slug: wawanesa-commercial-small-business-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/wawanesa/security/wawanesa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wawanesa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wawanesa/authentication/wawanesa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wawanesa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wawanesa/scopes/wawanesa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wawanesa-scopes.yml
- group: agent
  href: https://artifacts.apis.io/wawanesa/well-known/wawanesa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wawanesa-well-known.yml
- group: design
  href: https://artifacts.apis.io/wawanesa/conformance/wawanesa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wawanesa-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://csio.com/news/wawanesa-insurance-achieves-api-security-standards-certification-safeguarding-data-and
- group: agent
  href: https://artifacts.apis.io/wawanesa/llms/wawanesa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wawanesa-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.wawanesa.com/canada/
- group: company
  title: ''
  type: Blog
  url: https://www.wawanesa.com/canada/blog/
- group: company
  title: ''
  type: News
  url: https://www.wawanesa.com/canada/news/
- group: start
  title: ''
  type: PartnerPortal
  url: https://brokerplatform.wawanesa.com/
- group: start
  title: ''
  type: Login
  url: https://login.brokerplatform.wawanesa.com/
- group: start
  title: ''
  type: CustomerPortal
  url: https://membercentre.wawanesa.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.wawanesa.com/canada/contact-us/inquiries-and-feedback.html
- group: operate
  title: ''
  type: Support
  url: https://www.wawanesa.com/canada/contact-us/inquiries-and-feedback.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wawanesa.com/canada/pip/about-privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wawanesa.com/canada/pip/terms-and-conditions.html
- group: company
  title: ''
  type: Careers
  url: https://www.wawanesa.com/jobs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wawanesa-insurance
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wawanesa
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/wawanesainsurance
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/wawanesa
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/wawanesacanada
- group: commercial
  href: https://artifacts.apis.io/wawanesa/terms/wawanesa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wawanesa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wawanesa/privacy/wawanesa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wawanesa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wawanesa/eligibility/wawanesa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wawanesa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wawanesa/data-license/wawanesa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wawanesa-data-license.yml
created: '2026-07-25'
description: 'The Wawanesa Mutual Insurance Company, founded in 1896 in Wawanesa, Manitoba and headquartered in Winnipeg, is one of Canada''s largest property and casualty mutual insurers, writing auto, home, condo, tenant, seasonal residence, farm and commercial lines across every province and territory through a 100% independent broker distribution model, alongside its wholly-owned life and group subsidiary Wawanesa Life. Wawanesa runs its policy, claims and billing on Guidewire InsuranceSuite following a roughly $300 million Strategic Systems Renewal that made it one of the first Canadian insurers to put its entire product suite online, and it has announced a broker-facing API programme — most notably a Commercial Small Business API aligned to CSIO data standards that supports real-time rating, quoting and binding — plus CSIO My Proof of Insurance electronic pink slips. None of that surface is public: Wawanesa publishes no developer portal, no API reference, no OpenAPI, and no self-serve
  signup. Probes of developer./developers./docs. wawanesa.com do not resolve, api.wawanesa.com answers 403 at the root, and the only integration path is the Salesforce-based Broker Platform behind an Okta login with onboarding brokered by a Wawanesa Business Development representative. Canada has no open-insurance mandate — Consumer-Driven Banking excludes insurance outright — so the connectivity layer here is CSIO, not ACORD, and the honest posture is partner-gated with no public API. What Wawanesa does publish is certification: it holds CSIO''s API Security Standards Certification (2024-10-29), was the first CSIO member certified in JSON API Standards for Billing (2025-02-05), was the first insurer to attain Claims eDocs Certification (2022-04-04), and contributed nine reusable API packages — Quote, New Business, Policy Inquiry, Policy Update List, Policy Cancellation, Risk Appetite, Required Fields, Billing Inquiry and eDocs — to CSIO''s Reusable Services Library for other carriers and
  BMS vendors to implement.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Wawanesa Insurance
nav: Providers
network: true
overview: 'Wawanesa Insurance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Canada, Property and Casualty, Carrier, and Mutual Insurer.


  Wawanesa Insurance''s developer surface includes authentication, engineering blog, product news, support, YouTube channel, and 22 more developer resources.'
random_paper: 15
scopes:
- name: Wawanesa Insurance Scopes
  scope_count: 0
  slug: wawanesa-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.2
      facet: regulatory
      mean: 16.6
      score: 31.3
      weight: 0.15
    base: 23.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.94
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wawanesa/wawanesa-2026-09-02T170501.png
security:
- kind: authentication
  name: Wawanesa Insurance Authentication
  slug: wawanesa-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Wawanesa Insurance Domain Security
  slug: wawanesa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wawanesa
tags:
- Insurance
- Canada
- Property and Casualty
- Carrier
- Mutual Insurer
- Commercial Lines
- Personal Lines
- Underwriting
- Claims
- Policy Administration
- CSIO
website: https://www.wawanesa.com/canada/
---
