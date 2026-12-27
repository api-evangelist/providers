---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only REST API over the Financial Services Register, the FCA's public record of authorised firms, individuals, funds and appointed representatives. Resources are addressed by Firm Reference Number
  name: FCA Financial Services Register API
  slug: fca-financial-services-register-api
- description: Anonymous machine-to-machine query interface over the file artefacts the FCA publishes through data.fca.org.uk, documented in the FCA's own FIRDS and FITRS technical specifications. It is an OpenSearc
  name: FCA Data Publication API (FIRDS / FITRS)
  slug: fca-data-publication-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/fca-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/fca-uk/security/fca-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fca-uk-domain-security.yml
- group: other
  href: https://artifacts.apis.io/fca-uk/hosts/fca-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fca-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/fca-uk/vendors/fca-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fca-uk-vendors.yml
- group: other
  title: ''
  type: x-coverage
  url: https://register.fca.org.uk/Developer/s/
- group: company
  title: ''
  type: Website
  url: https://www.fca.org.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fca.org.uk/firms/financial-services-register
- group: other
  title: ''
  type: Handbook
  url: https://handbook.fca.org.uk/
- group: other
  title: ''
  type: Data
  url: https://www.fca.org.uk/data
- group: start
  title: ''
  type: Registers
  url: https://data.fca.org.uk/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/financial-conduct-authority
- group: company
  title: ''
  type: Blog
  url: https://www.fca.org.uk/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://register.fca.org.uk/Developer/s/
- group: docs
  title: ''
  type: APIReference
  url: https://register.fca.org.uk/Developer/s/
- group: start
  title: ''
  type: SignUp
  url: https://register.fca.org.uk/Developer/ShAPI_LoginPage?ec=302&startURL=%2FDeveloper%2Fs%2F
- group: operate
  title: ''
  type: Support
  url: https://www.fca.org.uk/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fca.org.uk/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fca.org.uk/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fca.org.uk/firms/financial-services-register/data-extract
- group: auth
  href: https://artifacts.apis.io/fca-uk/authentication/fca-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fca-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/fca-uk/conventions/fca-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fca-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/fca-uk/errors/fca-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fca-uk-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/fca-uk/rate-limits/fca-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fca-uk-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fca-uk/lifecycle/fca-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fca-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fca-uk/conformance/fca-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fca-uk-conformance.yml
- group: design
  href: https://artifacts.apis.io/fca-uk/data-model/fca-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fca-uk-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fca-uk/well-known/fca-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fca-uk-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/fca-uk/terms/fca-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fca-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fca-uk/privacy/fca-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fca-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fca-uk/eligibility/fca-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fca-uk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fca-uk/ai-preferences/fca-uk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fca-uk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fca-uk/data-license/fca-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fca-uk-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://api.data.fca.org.uk/mcp
  - status: 401
    url: https://register.fca.org.uk/mcp/v1
  - status: 200
    url: https://www.fca.org.uk/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-25'
description: 'The Financial Conduct Authority (FCA) is the United Kingdom''s conduct regulator for around 42,000 financial services firms and the prudential regulator for most non-bank firms, operating alongside the Prudential Regulation Authority under the dual-regulation model. In insurance the FCA owns conduct regulation of general insurance and protection markets through ICOBS and the Consumer Duty, authorises and supervises insurers, Lloyd''s managing agents, MGAs, brokers and appointed representatives, and publishes market-wide insurance data such as the annual General Insurance Value Measures. Its API posture is that of a regulator, not a carrier: there is no open-insurance obligation in the UK and the FCA publishes no insurance product API of its own. It does operate two genuine public APIs. The Financial Services Register API at register.fca.org.uk/services/V0.1 exposes firm, individual and fund authorisation records including insurance permissions and appointed-representative relationships;
  access is free and self-serve but the developer portal and its reference documentation sit behind a Salesforce registration login, and authentication is by X-Auth-Email and X-Auth-Key headers. The data publication API at api.data.fca.org.uk is an anonymous OpenSearch-style query interface over FIRDS and FITRS file artefacts, documented in the FCA''s own published technical specifications — markets reference data, not insurance data. Neither API has an OpenAPI definition. Everything else the FCA publishes for the insurance market is documents and spreadsheets: the Handbook, market bulletins, consultation papers, and XLSX data releases. The FCA''s Open Finance roadmap of 14 April 2026 names insurance as an in-scope sector but remains a vision document, with a formal discussion paper on the first scheme not due until Q4 2026, so no insurance data-sharing API mandate exists. No ACORD reference appears anywhere on fca.org.uk.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Financial Conduct Authority
nav: Providers
network: true
overview: 'Financial Conduct Authority is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Regulator, Market Infrastructure, and Financial Services.


  Financial Conduct Authority''s developer surface includes documentation, engineering blog, API reference, signup flow, support, pricing, authentication, and 25 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 1
  name: Financial Conduct Authority Rate Limits
  slug: fca-uk-rate-limits
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.6
      score: 26.1
      weight: 0.15
    base: 31.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.41
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 32.4
  provenance:
    conformance: first-party
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fca-uk/fca-uk-2026-07-25T214305.png
security:
- kind: authentication
  name: Financial Conduct Authority Authentication
  slug: fca-uk-authentication
  summary_line: apiKey/none · 2 schemes
- kind: domain-security
  name: Financial Conduct Authority Domain Security
  slug: fca-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fca-uk
tags:
- Insurance
- United Kingdom
- Regulator
- Market Infrastructure
- Financial Services
- Public Register
- Conduct Regulation
- Open Finance
- Insurance Intermediaries
- Risk Data
- Market Data
- Reference Data
- MiFID II
website: https://www.fca.org.uk/
---
