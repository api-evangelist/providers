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
  href: https://artifacts.apis.io/budget-direct/security/budget-direct-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/budget-direct-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/budget-direct/security/budget-direct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/budget-direct-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.budgetdirect.com.au/
- group: company
  title: ''
  type: About
  url: https://www.budgetdirect.com.au/about-us.html
- group: operate
  title: ''
  type: Contact
  url: https://www.budgetdirect.com.au/contact-us.html
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/budget-direct
- group: operate
  title: ''
  type: PressReleases
  url: https://www.budgetdirect.com.au/about-us/media-releases.html
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.budgetdirect.com.au/about-us/code-of-practice.html
- group: other
  title: ''
  type: ParentOrganization
  url: https://www.autogeneral.com.au/
- group: company
  title: ''
  type: Partners
  url: https://www.autogeneral.com.au/partners/
- group: operate
  title: ''
  type: Support
  url: https://www.budgetdirect.com.au/contact-us.html
- group: start
  title: ''
  type: Login
  url: https://www.budgetdirect.com.au/existing-customers/policy-manager.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.budgetdirect.com.au/start/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.budgetdirect.com.au/start/privacy-policy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AutoGeneral
- group: auth
  title: ''
  type: Compliance
  url: https://www.budgetdirect.com.au/about-us/code-of-practice.html
- group: auth
  title: ''
  type: Security
  url: https://www.autogeneral.com.au/docs/ag-external-vulnerability-disclosure-policy.pdf
- group: auth
  href: https://artifacts.apis.io/budget-direct/well-known/budget-direct-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/budget-direct-security.txt
- group: agent
  href: https://artifacts.apis.io/budget-direct/well-known/budget-direct-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/budget-direct-well-known.yml
- group: design
  href: https://artifacts.apis.io/budget-direct/conformance/budget-direct-conformance.yml
  title: ''
  type: Conformance
  url: conformance/budget-direct-conformance.yml
- group: agent
  href: https://artifacts.apis.io/budget-direct/llms/budget-direct-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/budget-direct-llms.txt
- group: commercial
  href: https://artifacts.apis.io/budget-direct/terms/budget-direct-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/budget-direct-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/budget-direct/eligibility/budget-direct-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/budget-direct-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/budget-direct/ai-preferences/budget-direct-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/budget-direct-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/budget-direct/data-license/budget-direct-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/budget-direct-data-license.yml
created: '2026-07-25'
description: 'Budget Direct is one of Australia''s largest direct-to-consumer general insurance brands, operated from Toowong, Queensland by Auto & General Services Pty Ltd (ABN 61 003 617 909) with general insurance products issued by Auto & General Insurance Company Limited (ABN 42 111 586 353), an APRA-authorised insurer. The brand sells car, home and contents, motorcycle, travel, pet and life insurance plus roadside assistance direct to Australian consumers online and by phone, with life cover underwritten by NobleOak Life Limited and travel cover by Zurich Australian Insurance Limited. Its parent, Auto & General, also white-labels personal lines through distribution partners including Qantas, Coles Insurance, ING and Oceania Insurance. Budget Direct publishes NO public self-serve developer portal and NO public API. Every candidate developer host was probed on 2026-07-25 — developer., developers., docs., api., partners., portal., broker., sandbox. and apis.budgetdirect.com.au all fail
  DNS resolution, and /developers, /developer, /api, /partners and /integrations all return HTTP 404 — while the full 738-URL sitemap contains no developer, API or integration page. Quote, bind, issue and claim (FNOL) exist only as consumer web journeys and a logged-in existing-customer self-service area; there is no documented machine surface for any of them. The parent domain does carry an Apigee gateway hostname (api.autogeneral.com.au, CNAME to autogeneral-prod.apigee.net, preconnect-hinted by the consumer site) but it is first-party and undocumented, with no developer portal, no OpenAPI, no ACORD/AL3 reference anywhere on either site, and partner integration handled as private commercial arrangements through Auto & General. This record is an honest stub: an APRA-regulated Australian carrier with no public API surface. The only machine-readable documents it serves are an RFC 9116 /.well-known/security.txt pointing at Auto & General''s published external vulnerability disclosure policy,
  and the Apple and Android app-association files for its Fuel Discounts mobile app.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Budget Direct
nav: Providers
network: true
overview: 'Budget Direct is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Australia, Property and Casualty, Direct to Consumer Insurance, and Auto Insurance.


  Budget Direct''s developer surface includes support and 24 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 16.6
      score: 28.0
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 20.6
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
screenshot: https://apis.io/screenshots/budget-direct/budget-direct-2026-07-25T204030.png
security:
- kind: domain-security
  name: Budget Direct Domain Security
  slug: budget-direct-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Budget Direct Vulnerability Disclosure
  slug: budget-direct-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: budget-direct
tags:
- Insurance
- Australia
- Property and Casualty
- Direct to Consumer Insurance
- Auto Insurance
- Home Insurance
- Travel Insurance
- Life Insurance
- Underwriting
- Claims
- Carrier
website: https://www.budgetdirect.com.au/
---
