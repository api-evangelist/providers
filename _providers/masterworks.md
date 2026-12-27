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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The single GraphQL endpoint behind the Masterworks web and mobile apps, covering art offerings, artists, auction and repeat-sale data, contributions, agreements and e-signature, KYC and accreditation,
  name: Masterworks GraphQL API
  slug: masterworks-graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/masterworks/security/masterworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masterworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.masterworks.com/
- group: docs
  href: https://artifacts.apis.io/masterworks/graphql/masterworks-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/masterworks-graphql.yml
- group: auth
  href: https://artifacts.apis.io/masterworks/authentication/masterworks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/masterworks-authentication.yml
- group: design
  href: https://artifacts.apis.io/masterworks/conventions/masterworks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/masterworks-conventions.yml
- group: design
  href: https://artifacts.apis.io/masterworks/errors/masterworks-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/masterworks-error-codes.yml
- group: design
  href: https://artifacts.apis.io/masterworks/data-model/masterworks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/masterworks-data-model.yml
- group: design
  href: https://artifacts.apis.io/masterworks/lifecycle/masterworks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/masterworks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/masterworks/conformance/masterworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/masterworks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/masterworks/llms/masterworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masterworks-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://knowledge.masterworks.com/en/knowledge
- group: company
  title: ''
  type: Blog
  url: https://www.masterworks.com/academy/posts
- group: company
  title: ''
  type: BlogRSS
  url: https://www.masterworks.com/academy/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MasterworksIO
- group: start
  title: ''
  type: SignUp
  url: https://www.masterworks.com/wizard/membership/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.masterworks.com/about/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.masterworks.com/about/privacy
- group: company
  title: ''
  type: About
  url: https://www.masterworks.com/about/about-masterworks
- group: other
  title: ''
  type: HowItWorks
  url: https://www.masterworks.com/about/how-it-works
- group: auth
  title: ''
  type: Disclosure
  url: https://www.masterworks.com/about/disclosure
- group: company
  title: ''
  type: Careers
  url: https://masterworks.breezy.hr/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/masterworks_stock/
- group: commercial
  href: https://artifacts.apis.io/masterworks/terms/masterworks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/masterworks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/masterworks/privacy/masterworks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/masterworks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/masterworks/eligibility/masterworks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/masterworks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/masterworks/ai-preferences/masterworks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/masterworks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/masterworks/data-license/masterworks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/masterworks-data-license.yml
created: '2026-08-04'
description: 'Masterworks is a New York fintech platform that securitizes blue-chip contemporary art. Founded in 2017 and headquartered at 1 World Trade Center, it acquires paintings by artists such as Picasso, Basquiat, Warhol, Monet and Banksy, places each work in its own LLC, files it with the SEC as a separate Regulation A offering, and sells fractional shares to retail investors — who can also trade those shares with each other on a Masterworks-operated secondary market. The company runs a consumer web app, iOS/Android apps and an "Academy" education site, all backed by a single GraphQL endpoint at api.masterworks.com/graphql. Masterworks publishes no developer program, no OpenAPI, no API documentation and no SDKs: the GraphQL endpoint is the private backend for its own clients. It does, however, answer anonymous schema introspection, so the full machine-readable contract — 516 queries, 621 mutations, 5 subscriptions and 1,584 types — is publicly readable even though every data operation
  returns 401 invalidAuthentication without a user token.'
image: https://www.masterworks.com/mwlogo-400x100.png
layout: provider
modified: '2026-08-04'
name: Masterworks
nav: Providers
network: true
overview: 'Masterworks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Art, Art Investing, Alternative Investments, Fintech, and Investing.


  Masterworks'' developer surface includes authentication, support, engineering blog, signup flow, and 23 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.6
      score: 18.1
      weight: 0.15
    base: 24.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.15
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 24.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/masterworks/masterworks-2026-08-07T172123.png
security:
- kind: authentication
  name: Masterworks Authentication
  slug: masterworks-authentication
  summary_line: bearer-token · 2 schemes
- kind: domain-security
  name: Masterworks Domain Security
  slug: masterworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: masterworks
tags:
- Art
- Art Investing
- Alternative Investments
- Fintech
- Investing
- Securities
- Fractional Ownership
- Secondary Market
- Wealth Management
- Regulation A
- GraphQL
website: https://www.masterworks.com/
---
