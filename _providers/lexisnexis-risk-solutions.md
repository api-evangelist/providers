---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
api_count: 7
apis:
- description: C.L.U.E. Auto is a contributory claim-history information exchange containing up to seven years of personal automobile claims matching the search criteria, used by carriers during quoting and underwri
  name: C.L.U.E. Auto
  slug: clue-auto
- description: C.L.U.E. Auto combined with Current Carrier, which identifies the carriers of existing or previous insurance policies so an underwriter can validate coverage and underwriting information and assess au
  name: C.L.U.E. Auto with Current Carrier
  slug: clue-auto-with-current-carrier
- description: Driver Discovery identifies potentially undisclosed drivers residing at an applicant's address, helping auto insurance carriers detect additional household drivers that were not declared on the applic
  name: Driver Discovery
  slug: driver-discovery
- description: InsurView leverages one of the industry's largest collections of public records and other data sources to provide a view of the consumer that complements traditional insurance scoring. Listed as an AP
  name: InsurView
  slug: insurview
- description: Motor Vehicle Record data allows insurance companies to evaluate driver histories consistently in all fifty states, sourced from state departments of motor vehicles. Listed as an API product on the Le
  name: Motor Vehicle Record (MVR)
  slug: motor-vehicle-record
- description: VIN Services provides vehicle registration and title data keyed on the vehicle identification number, used in auto quoting, underwriting and prefill. Listed as an API product on the LexisNexis Risk So
  name: VIN Services
  slug: vin-services
- description: LexisNexis Emailage is an email and IP address fraud-risk scoring API acquired by LexisNexis Risk Solutions in 2020. It returns a real-time risk score and advice band for an email address and/or IP ad
  name: LexisNexis Emailage
  slug: emailage
artifact_total: 11
common:
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/lexisnexis-risk-solutions/emailage-public-clients/blob/main/SECURITY.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/lexisnexis-risk-solutions/emailage-public-clients/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/security/lexisnexis-risk-solutions-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lexisnexis-risk-solutions-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/security/lexisnexis-risk-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexisnexis-risk-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://risk.lexisnexis.com/
- group: docs
  title: LexisNexis Risk Solutions Developer Portal (SwaggerHub Portal, login required for docs)
  type: Documentation
  url: https://developer.lexisnexisrisk.com/
- group: other
  title: Insurance industry solutions
  type: Insurance
  url: https://risk.lexisnexis.com/insurance
- group: other
  title: ''
  type: Products
  url: https://risk.lexisnexis.com/products
- group: company
  title: Insurance Alliance Program
  type: Partners
  url: https://risk.lexisnexis.com/about-us/alliance-partnerships/insurance
- group: other
  title: Industry Organization Alliances - ACORD, InsurTech Express, LOMA
  type: Standards
  url: https://risk.lexisnexis.com/about-us/alliance-partnerships/insurance/industry-organization
- group: operate
  title: Customer Support Hub
  type: Support
  url: https://lnrs.my.site.com/CustomerSupportHub/s/
- group: start
  title: Product sign-in - Insurance Solutions portal
  type: Login
  url: https://risk.lexisnexis.com/insurance
- group: company
  title: Insights and Resources
  type: Blog
  url: https://risk.lexisnexis.com/insights-resources
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lexisnexis-risk-solutions
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/LexisNexisRisk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://risk.lexisnexis.com/corporate/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://risk.lexisnexis.com/terms
- group: commercial
  title: ''
  type: LegalNotices
  url: https://risk.lexisnexis.com/legal-notices
- group: other
  title: ''
  type: CookiePolicy
  url: https://risk.lexisnexis.com/corporate/cookie-policy
- group: commercial
  title: ''
  type: DataPrivacy
  url: https://risk.lexisnexis.com/corporate/data-privacy
- group: start
  title: LexisNexis Developer Portal - SwaggerHub Portal instance (portal subdomain lnrs-baw)
  type: DeveloperPortal
  url: https://developer.lexisnexisrisk.com/
- group: build
  title: Software and Documentation for LexisNexis Risk Solutions
  type: GitHubOrganization
  url: https://github.com/lexisnexis-risk-solutions
- group: build
  title: Emailage public client libraries monorepo
  type: SourceCode
  url: https://github.com/lexisnexis-risk-solutions/emailage-public-clients
- group: operate
  title: Business Services status (Atlassian Statuspage, public v2 API)
  type: StatusPage
  url: https://status.lexisnexisrisk.com/
- group: design
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/lifecycle/lexisnexis-risk-solutions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lexisnexis-risk-solutions-lifecycle.yml
- group: auth
  title: RFC 9116 security.txt - security@lexisnexis.com disclosure contact
  type: Security
  url: https://www.lexisnexis.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/security/lexisnexis-risk-solutions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lexisnexis-risk-solutions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/well-known/lexisnexis-risk-solutions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexisnexis-risk-solutions-security.txt
- group: agent
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/well-known/lexisnexis-risk-solutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexisnexis-risk-solutions-well-known.yml
- group: auth
  title: Trust centre - SOC 2, ISO 27001, HIPAA, GDPR
  type: Compliance
  url: https://trust.lexisnexis.com/
- group: design
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/conformance/lexisnexis-risk-solutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lexisnexis-risk-solutions-conformance.yml
- group: build
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/packages/lexisnexis-risk-solutions-packages.yml
  title: ''
  type: Packages
  url: packages/lexisnexis-risk-solutions-packages.yml
- group: build
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/packages/lexisnexis-risk-solutions-packages.yml
  title: First-party Emailage client libraries (Python, Ruby, .NET, Go, Java, PHP, JavaScript)
  type: SDKs
  url: packages/lexisnexis-risk-solutions-packages.yml
- group: auth
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/authentication/lexisnexis-risk-solutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lexisnexis-risk-solutions-authentication.yml
- group: design
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/conventions/lexisnexis-risk-solutions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lexisnexis-risk-solutions-conventions.yml
- group: start
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/sandbox/lexisnexis-risk-solutions-sandbox.yml
  title: Emailage sandbox environment
  type: Sandbox
  url: sandbox/lexisnexis-risk-solutions-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/llms/lexisnexis-risk-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexisnexis-risk-solutions-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/terms/lexisnexis-risk-solutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lexisnexis-risk-solutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/privacy/lexisnexis-risk-solutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lexisnexis-risk-solutions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/eligibility/lexisnexis-risk-solutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lexisnexis-risk-solutions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/ai-preferences/lexisnexis-risk-solutions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lexisnexis-risk-solutions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lexisnexis-risk-solutions/data-license/lexisnexis-risk-solutions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lexisnexis-risk-solutions-data-license.yml
created: '2026-07-25'
description: 'LexisNexis Risk Solutions is the risk-data and analytics arm of RELX, headquartered in Alpharetta, Georgia, and one of the small number of intermediaries that sit between United States property and casualty carriers and the distribution channel. In insurance it does not underwrite risk; it sells the contributory databases and scores that carriers rate against — C.L.U.E. Auto claims history, Current Carrier prior-coverage verification, Motor Vehicle Records across all fifty states, Driver Discovery undisclosed-driver detection, InsurView public-records attributes and VIN Services vehicle data — alongside telematics exchange, data prefill, fraud detection, claims and life-insurance underwriting products. Because the United States has no federal insurance regulator and no open-insurance mandate, value in this market accrued to exactly this layer rather than to the carriers, and LexisNexis Risk reaches its customers through carrier policy-administration and rating systems (a Guidewire
  PolicyCenter marketplace listing for Motor Vehicle Records is the visible example) rather than through an open API. Its API posture reflects that: a real first-party developer portal exists at developer.lexisnexisrisk.com, built on SwaggerHub Portal, and it publicly enumerates six insurance API products with descriptions — but every product page redirects an anonymous visitor to a session-expired login screen. No OpenAPI or Swagger definition, no base URL, no scopes, no webhook catalog and no Postman collection are published to the open web. Access is contract-first and partner-gated; the six entries below are recorded as named, first-party-documented API products whose reference documentation is behind authentication.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: LexisNexis Risk Solutions
nav: Providers
network: true
overview: 'LexisNexis Risk Solutions is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United States, Risk Data, Property and Casualty, and Underwriting.


  LexisNexis Risk Solutions'' developer surface includes documentation, support, engineering blog, authentication, sandbox, and 37 more developer resources.'
random_paper: 39
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 16.6
      score: 25.3
      weight: 0.15
    - against: base
      contribution: 0.4
      facet: open_source
      score: 35.0
      weight: 0.1
    base: 30.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 62.5
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 35.0
  previous_composite: 32.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexisnexis-risk-solutions/lexisnexis-risk-solutions-2026-07-25T224959.png
security:
- kind: authentication
  name: LexisNexis Risk Solutions Authentication
  slug: lexisnexis-risk-solutions-authentication
  summary_line: oauth1/oauth2 · 2 schemes
- kind: domain-security
  name: LexisNexis Risk Solutions Domain Security
  slug: lexisnexis-risk-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LexisNexis Risk Solutions Vulnerability Disclosure
  slug: lexisnexis-risk-solutions-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: LexisNexis Risk Solutions Trust Center
  slug: lexisnexis-risk-solutions-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: lexisnexis-risk-solutions
tags:
- Insurance
- United States
- Risk Data
- Property and Casualty
- Underwriting
- Claims
- Life Insurance
- Auto Insurance
- Data Analytics
website: https://risk.lexisnexis.com/
---
