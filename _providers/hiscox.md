---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
api_count: 4
apis:
- description: Partner-facing eligibility lookup that returns the list of US states and the Hiscox products offered by profession, used to determine whether a risk can be quoted before a quote is requested. Listed a
  name: Hiscox Eligibility API
  slug: hiscox-eligibility-api
- description: Partner-facing quoting API that returns a competitive general liability, professional liability, business owner's policy (BOP) and/or cyber quote for purchase via partner portals or APIs. Listed as Ac
  name: Hiscox Quote API v4
  slug: hiscox-quote-api
- description: Partner-facing payment API that initiates the Hiscox policy payment process, completing the quote-to-buy flow for partner-distributed small business policies. Listed as Active on the public Hiscox Dev
  name: Hiscox Setup Payment API
  slug: hiscox-setup-payment-api
- description: Hiscox London Market API-based solution for underwriting small cargo and stock throughput risks, launched 30 June 2025 and distributed through broker partners acting as coverholders. Provides near-ins
  name: Hiscox Cargo API
  slug: hiscox-cargo-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/hiscox/security/hiscox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiscox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hiscoxgroup.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hiscox.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hiscox.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hiscox.com/apis
- group: operate
  title: ''
  type: FAQ
  url: https://developer.hiscox.com/frequently-asked-questions
- group: operate
  title: ''
  type: Support
  url: https://developer.hiscox.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.hiscox.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hiscox.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://developer.hiscox.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hiscox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hiscox
- group: start
  title: Partner With Us - request access to the Quote and Buy APIs
  type: GettingStarted
  url: https://developer.hiscox.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.hiscoxgroup.com/news/blog
- group: auth
  title: Cyber Essentials Plus accreditation (UK Government backed scheme, annually retested)
  type: Compliance
  url: https://www.hiscoxgroup.com/news/blog/hiscox-gains-cyber-essentials-plus-accreditation
- group: auth
  href: https://artifacts.apis.io/hiscox/authentication/hiscox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hiscox-authentication.yml
- group: design
  href: https://artifacts.apis.io/hiscox/conventions/hiscox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hiscox-conventions.yml
- group: start
  href: https://artifacts.apis.io/hiscox/sandbox/hiscox-sandbox.yml
  title: SDBX - production-like sandbox, free to approved partners
  type: Sandbox
  url: sandbox/hiscox-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hiscox/lifecycle/hiscox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hiscox-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hiscox/conformance/hiscox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hiscox-conformance.yml
- group: build
  href: https://artifacts.apis.io/hiscox/packages/hiscox-packages.yml
  title: ''
  type: Packages
  url: packages/hiscox-packages.yml
- group: agent
  href: https://artifacts.apis.io/hiscox/llms/hiscox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hiscox-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hiscox/terms/hiscox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hiscox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hiscox/privacy/hiscox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hiscox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hiscox/compliance/hiscox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hiscox-compliance.yml
- group: other
  href: https://artifacts.apis.io/hiscox/eligibility/hiscox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hiscox-eligibility.yml
created: '2026-07-25'
description: 'Hiscox Ltd is a diversified international specialist insurance and reinsurance group with roots in the Lloyd''s of London market dating to 1901, domiciled in Bermuda and listed on the London Stock Exchange, operating from 31 offices across 13 countries. Its home market is the United Kingdom, where it underwrites through three segments: Hiscox Retail (small business, professional and specialty personal lines sold direct and through brokers in the UK, Europe and the USA), Hiscox London Market (larger and more complex specialty risks written out of London for a worldwide client base, including marine, energy, aviation, specialty property and casualty, and cyber), and Hiscox Re & ILS (reinsurance and insurance-linked securities). Its API posture is partner-gated rather than public. Hiscox operates a genuine first-party developer portal at developer.hiscox.com serving its US small-business arm, and that portal publicly enumerates three active APIs - Eligibility, Quote v4 and Setup
  Payment - but every reference document, sandbox credential and OpenAPI/Swagger file sits behind a login that is only issued after a Hiscox Partnership Manager approves a commercial partnership. There is no self-serve signup, no downloadable specification and no public claims or FNOL API. The group does ship APIs outside that portal: Hiscox London Market launched a Cargo API for small cargo and stock throughput risks in June 2025, built in-house and distributed through broker partners as coverholders, but it has no developer portal listing, no documentation and no specification - it is announced through the newsroom and reached through a broker partnership. Authentication is OAuth 2.0 plus a partner-issued API key over TLS 1.2 only, all APIs are REST, and both XML and JSON are supported. Hiscox''s most concrete open-standards footprint is ACORD rather than REST: in July 2025 ACORD and Howden announced that ACORD Standards for digital accounting and invoicing went live in the UK retail insurance
  market with Hiscox as the receiving insurer, responding in real time to Howden''s digital invoices through the ACORD Solutions Group ADEPT (ACORD Data Exchange Platform & Translator) receiver portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Hiscox
nav: Providers
network: true
overview: 'Hiscox is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Property and Casualty, Specialty Insurance, and Cyber Insurance.


  Hiscox''s developer surface includes documentation, API reference, FAQ, support, signup flow, getting-started guide, engineering blog, and 19 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 16.6
      score: 21.0
      weight: 0.15
    base: 31.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 62.5
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 32.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hiscox/hiscox-2026-07-25T221253.png
security:
- kind: authentication
  name: Hiscox Authentication
  slug: hiscox-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Hiscox Domain Security
  slug: hiscox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hiscox
tags:
- Insurance
- United Kingdom
- Property and Casualty
- Specialty Insurance
- Cyber Insurance
- Underwriting
- Reinsurance
- Lloyd's of London
- Small Business Insurance
- Quotes
- ACORD
- Carrier
- Cargo
- Marine
- Payments
- API Gateway
website: https://www.hiscoxgroup.com/
---
