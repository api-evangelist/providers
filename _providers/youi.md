---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:No Public API
  - description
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
  href: https://artifacts.apis.io/youi/security/youi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/youi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/youi/security/youi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youi-domain-security.yml
- group: auth
  title: Security vulnerability disclosure policy
  type: Security
  url: https://www.youi.com.au/about-us/security-vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/youi/well-known/youi-well-known.yml
  title: Well-known probe index (all hosts)
  type: WellKnown
  url: well-known/youi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/youi/well-known/youi-security.txt
  title: security.txt (harvested verbatim)
  type: SecurityTxt
  url: well-known/youi-security.txt
- group: design
  href: https://artifacts.apis.io/youi/conformance/youi-conformance.yml
  title: Standards and regulatory conformance posture
  type: Conformance
  url: conformance/youi-conformance.yml
- group: auth
  title: General Insurance Code of Practice signatory
  type: Compliance
  url: https://www.youi.com.au/documents/code-of-practice
- group: build
  href: https://artifacts.apis.io/youi/packages/youi-packages.yml
  title: Package registry probe results (no first-party libraries)
  type: Packages
  url: packages/youi-packages.yml
- group: agent
  href: https://artifacts.apis.io/youi/llms/youi-llms.txt
  title: llms.txt for Youi
  type: LLMsTxt
  url: llms/youi-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.youi.com.au/
- group: company
  title: ''
  type: About
  url: https://www.youi.com.au/about-us
- group: start
  title: ''
  type: CustomerPortal
  url: https://portal.youi.com.au/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.youi.com.au/.well-known/security.txt
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.youi.com.au/about-us/security-vulnerability-disclosure-policy
- group: operate
  title: ''
  type: Support
  url: https://www.youi.com.au/contact
- group: company
  title: ''
  type: Blog
  url: https://www.youi.com.au/you-connect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.youi.com.au/documents/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.youi.com.au/documents/terms-of-use
- group: start
  title: Customer policy login (no developer sign-up exists)
  type: Login
  url: https://secure.youi.com.au/Authentication/PolicyLogin.aspx
- group: company
  title: ''
  type: Careers
  url: https://www.youi.com.au/about-us/careers
- group: commercial
  href: https://artifacts.apis.io/youi/terms/youi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/youi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/youi/privacy/youi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/youi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/youi/compliance/youi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/youi-compliance.yml
- group: docs
  href: https://artifacts.apis.io/youi/ai-preferences/youi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/youi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/youi/data-license/youi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/youi-data-license.yml
created: '2026-07-25'
description: Youi is an Australian general insurance carrier headquartered at Sippy Downs on the Queensland Sunshine Coast, authorised by APRA and operating under AFSL 316511 (ABN 79 123 074 733). It is a wholly owned subsidiary of Youi Holdings Pty Ltd, part of OUTsurance International Holdings, with the South African-listed OUTsurance Group as ultimate holding company. Youi writes personal and small-business property and casualty lines direct to consumers - car, NSW CTP Green Slip, SA CTP, motorcycle, caravan and trailer, watercraft, home building and contents, and small business cover including public liability - and is a member of the Insurance Council of Australia and a signatory to the General Insurance Code of Practice. Its positioning is direct-to-consumer telephone and online underwriting rather than broker distribution. On API posture the honest finding is that Youi publishes no public API surface at all. Probing on 2026-07-25 found no developer portal (the developer., developers.,
  docs. and api. subdomains do not resolve, and /developers, /api, /developer, /partners and /integrations all return HTTP 404), no downloadable OpenAPI or Swagger, no public Postman collection, no GraphQL, and no webhook or event catalog. The only integration-adjacent hosts are the customer self-service policy portal at portal.youi.com.au (HTTP 200, robots noindex, an Angular single-page app behind a login) and its private first-party backend portalapi.youi.com.au (HTTP 404 at root, serving no swagger or openapi document). No ACORD, AL3, ACORD XML, NGDS or IVANS reference was found anywhere on the public site. Australia's Consumer Data Right, which opened banking and energy, was designated for general insurance and then deferred, so no regulatory forcing function exists, and Youi's direct-to-consumer model gives it no broker or agency-management integration seam either. Recorded as partner-gated and customer-login-gated only, with no public self-serve API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Youi
nav: Providers
network: true
overview: 'Youi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Australia, Property and Casualty, General Insurance, and Auto Insurance.


  Youi''s developer surface includes support, engineering blog, and 23 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 16.6
      score: 28.0
      weight: 0.15
    base: 21.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 23.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/youi/youi-2026-09-02T171326.png
security:
- kind: domain-security
  name: Youi Domain Security
  slug: youi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Youi Vulnerability Disclosure
  slug: youi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: youi
tags:
- Insurance
- Australia
- Property and Casualty
- General Insurance
- Auto Insurance
- Home Insurance
- Business Insurance
- Compulsory Third Party
- Carrier
- Direct to Consumer
website: https://www.youi.com.au/
---
