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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Bupa Australia API estate, published through an Azure API Management managed developer portal at portal.api.bupa.com.au and served from the api.bupa.com.au gateway host. The portal is publicly rea
  name: Bupa Australia APIs (Integration Fabric)
  slug: bupa-australia-apis-integration-fabric
- description: The Bupa Chile API portal at apidoc.bupa.cl — an Angular single-page application that ships Swagger UI and renders API definitions fetched from the backend controller at https://api.bupa.cl/portal/ms-
  name: Portal de APIs Bupa (Bupa Chile)
  slug: portal-de-apis-bupa-bupa-chile
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.bupa.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bupa.com/news-and-press/news-and-stories
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bupa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bupa-digital
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.api.bupa.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://portal.api.bupa.com.au/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.api.bupa.com.au/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://portal.api.bupa.com.au/api-details
- group: operate
  href: https://artifacts.apis.io/bupa/changelog/bupa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bupa-changelog.yml
- group: start
  title: ''
  type: SignUp
  url: https://portal.api.bupa.com.au/signin
- group: operate
  title: ''
  type: Support
  url: https://www.bupa.com/contacts
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bupa.com.au/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bupa.com/important-notices/privacy-notices
- group: auth
  href: https://artifacts.apis.io/bupa/authentication/bupa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bupa-authentication.yml
- group: design
  href: https://artifacts.apis.io/bupa/conformance/bupa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bupa-conformance.yml
- group: design
  href: https://artifacts.apis.io/bupa/lifecycle/bupa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bupa-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/bupa/packages/bupa-packages.yml
  title: ''
  type: Packages
  url: packages/bupa-packages.yml
- group: agent
  href: https://artifacts.apis.io/bupa/llms/bupa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bupa-llms.txt
- group: auth
  href: https://artifacts.apis.io/bupa/security/bupa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bupa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bupa/security/bupa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bupa-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/bupa-aus-vdp-pro
- group: commercial
  href: https://artifacts.apis.io/bupa/terms/bupa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bupa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bupa/privacy/bupa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bupa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bupa/eligibility/bupa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bupa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bupa/ai-preferences/bupa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bupa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bupa/data-license/bupa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bupa-data-license.yml
created: '2026-07-25'
description: 'Bupa is a United Kingdom headquartered international healthcare group that writes private medical insurance and also runs the clinics, dental practices, hospitals and aged-care homes that deliver the care it funds. It has no shareholders, is owned by the British United Provident Association Limited and reinvests its profits, and operates market units across the UK, Australia and New Zealand, Spain and Latin America (Sanitas, Bupa Chile), Turkiye, Poland, Hong Kong SAR, India and the Middle East, plus the Bupa Global international private medical insurance business. Its lines of business are health insurance, health provision and aged care rather than property and casualty or life, so the ACORD data standards that shape the rest of the insurance sector are absent from its published surface. Bupa''s API posture is partner-gated: the group site bupa.com publishes no developer portal at all (developer, developers, docs and api subdomains do not resolve, and /developers, /api and
  /developer return 404), and the only first-party developer surfaces belong to market units. Bupa Australia runs a real Azure API Management developer portal at portal.api.bupa.com.au that returns HTTP 200 but lists no APIs publicly, instructing prospective consumers to contact the Bupa Integration Fabric Team to get access to API specifications; Bupa Chile runs apidoc.bupa.cl behind a Microsoft Entra ID login wall whose backend returns HTTP 401 to anonymous callers; and the Bupa Global portal host api-portal.bupaglobal.com no longer resolves. No public OpenAPI or Swagger definition, no Postman collection, no GraphQL or gRPC surface, and no event or webhook catalog could be confirmed anywhere on Bupa''s public web estate as of 2026-07-25, and none of the four insurance API verbs — quote, bind, issue or FNOL — is exposed to unauthenticated developers.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Bupa
nav: Providers
network: true
overview: 'Bupa is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Health Insurance, Life and Health, and Carrier.


  Bupa''s developer surface includes engineering blog, documentation, getting-started guide, API reference, changelog, signup flow, support, and 19 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.33
      facet: regulatory
      mean: 16.6
      score: 25.5
      weight: 0.15
    base: 31.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.52
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 32.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bupa/bupa-2026-07-25T204111.png
security:
- kind: authentication
  name: Bupa Authentication
  slug: bupa-authentication
  summary_line: oauth2/openIdConnect/apiKey · 3 schemes
- kind: domain-security
  name: Bupa Domain Security
  slug: bupa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bupa Vulnerability Disclosure
  slug: bupa-vulnerability-disclosure
  summary_line: Hackerone
slug: bupa
tags:
- Insurance
- United Kingdom
- Health Insurance
- Life and Health
- Carrier
- Healthcare
- Aged Care
- Claims
- Policy Administration
website: https://www.bupa.com/
---
