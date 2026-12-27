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
- description: Raenest provides a fintech platform but does not publish a public developer API. Documentation pages are available for users.
  name: Raenest API
  slug: raenest-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/raenest/llms/raenest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raenest-llms.txt
- group: auth
  href: https://artifacts.apis.io/raenest/well-known/raenest-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raenest-help-security.txt
- group: agent
  href: https://artifacts.apis.io/raenest/well-known/raenest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raenest-well-known.yml
- group: other
  href: https://artifacts.apis.io/raenest/hosts/raenest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raenest-hosts.yml
- group: build
  href: https://artifacts.apis.io/raenest/integrations/raenest-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/raenest-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/raenest/vendors/raenest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raenest-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.raenest.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Raenest
- group: company
  title: ''
  type: Website
  url: https://www.raenest.com
- group: company
  title: ''
  type: Blog
  url: https://raenest.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.raenest.com
- group: start
  title: ''
  type: SignUp
  url: https://app.raenest.com/register
- group: start
  title: ''
  type: Login
  url: https://app.raenest.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raenest.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raenest.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/raenest/security/raenest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raenest-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/raenest/terms/raenest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raenest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raenest/privacy/raenest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raenest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raenest/eligibility/raenest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raenest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/raenest/ai-preferences/raenest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/raenest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/raenest/data-license/raenest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raenest-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Raenest does not publish a public developer API or documentation for developers.
  evidence:
  - status: 200
    url: https://raenest.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Raenest, formerly known as Geegpay, is a global fintech platform that enables freelancers, creators, remote workers, students, and businesses across Africa and beyond to receive, send and spend money internationally. It offers multi‑currency accounts in USD, GBP, EUR, USDT and USDC, virtual and physical Visa cards, and supports payments from over 190 countries. Users can create invoices, invest in US stocks, hold stablecoins, and earn rewards, all through its mobile and web applications (app.raenest.com). Backed by QED Investors and Techstars, Raenest does not currently provide a public developer API, SDKs, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/raenest.png
layout: provider
modified: '2026-07-20'
name: Raenest
nav: Providers
network: true
overview: 'Raenest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Multi-Currency, and Cross-Border Payments.


  Raenest''s developer surface includes documentation, engineering blog, support, signup flow, and 17 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 19.5
      score: 14.4
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.37
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 20.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raenest/raenest-2026-09-02T152803.png
security:
- kind: domain-security
  name: Raenest Domain Security
  slug: raenest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raenest
tags:
- Company
- Fintech
- Payments
- Multi-Currency
- Cross-Border Payments
- Virtual Cards
- Invoicing
- Africa
website: https://www.raenest.com
---
