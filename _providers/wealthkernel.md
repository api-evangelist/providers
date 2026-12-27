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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
  score: 26.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'All-in-one REST API for digital investing: onboarding, accounts (GIA/ISA/JISA/SIPP), funding, custody, trading, portfolio management, transfers, cash savings, valuations, performance and reporting. OA'
  name: WealthKernel API
  slug: wealthkernel-api
artifact_total: 4
asyncapis:
- description: ''
  name: Wealthkernel Webhooks
  slug: wealthkernel-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/wealthkernel/security/wealthkernel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealthkernel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wealthkernel.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wealthkernel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wealthkernel.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wealthkernel.com/docs/api/2021-05-17
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wealthkernel.com/docs/api/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.wealthkernel.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wealthkernel
- group: start
  title: ''
  type: SignUp
  url: https://www.wealthkernel.com/enquiries
- group: operate
  title: ''
  type: Support
  url: https://www.wealthkernel.com/enquiries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wealthkernel.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wealthkernel.com/policies
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wealthkernel.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.wealthkernel.com/regulatory
- group: auth
  href: https://artifacts.apis.io/wealthkernel/authentication/wealthkernel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wealthkernel-authentication.yml
- group: design
  href: https://artifacts.apis.io/wealthkernel/conventions/wealthkernel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wealthkernel-conventions.yml
- group: design
  href: https://artifacts.apis.io/wealthkernel/conventions/wealthkernel-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wealthkernel-conventions.yml
- group: design
  href: https://artifacts.apis.io/wealthkernel/lifecycle/wealthkernel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wealthkernel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wealthkernel/asyncapi/wealthkernel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wealthkernel-webhooks.yml
- group: start
  href: https://artifacts.apis.io/wealthkernel/sandbox/wealthkernel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wealthkernel-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wealthkernel/conformance/wealthkernel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wealthkernel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wealthkernel/well-known/wealthkernel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wealthkernel-well-known.yml
- group: other
  href: https://artifacts.apis.io/wealthkernel/well-known/wealthkernel-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/wealthkernel-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/wealthkernel/data-model/wealthkernel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wealthkernel-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wealthkernel/llms/wealthkernel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wealthkernel-llms.txt
- group: other
  href: https://artifacts.apis.io/wealthkernel/privacy/wealthkernel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wealthkernel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wealthkernel/compliance/wealthkernel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wealthkernel-compliance.yml
created: '2026-07-17'
description: 'WealthKernel is a UK- and EU-regulated digital investing infrastructure provider that offers "investing as a service" through a single REST API. It supplies the building blocks fintechs, wealth managers and established businesses need to launch digital investing propositions: client onboarding with KYC/AML, tax-wrapper accounts (GIA, ISA, JISA, SIPP), account funding (BACS, CHAPS, open banking, direct debits), custody as a licensed UK custodian, fractional and multi-currency trading, portfolio management and rebalancing, cash savings, transfers, valuations, performance reporting and FCA transaction reporting. WealthKernel is authorised and regulated by the Financial Conduct Authority (FRN 723719), registered with Spain''s CNMV, and ISO 27001:2022 certified. The API is documented on Stoplight and secured with OAuth2 client-credentials via an OpenID Connect authorization server, with sandbox and production environments, webhooks and documented idempotency, pagination and eventual-consistency
  conventions.'
image: https://cdn.prod.website-files.com/60dee70f5b4eb4b1921e29e2/69e72e3dbb1f3b0c28b179ca_WK_Logo_2026_Light.svg
layout: provider
modified: '2026-07-21'
name: WealthKernel
nav: Providers
network: true
overview: 'WealthKernel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investing, Wealth Management, Brokerage, and Custody.


  The WealthKernel catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  WealthKernel''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, authentication, and 20 more developer resources.'
random_paper: 6
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 20.4
      score: 24.4
      weight: 0.15
    base: 43.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 44.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wealthkernel/wealthkernel-2026-08-17T082848.png
security:
- kind: authentication
  name: WealthKernel Authentication
  slug: wealthkernel-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: WealthKernel Domain Security
  slug: wealthkernel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wealthkernel
tags:
- Company
- Investing
- Wealth Management
- Brokerage
- Custody
- Fintech
- Investment API
- Embedded Finance
- ISA
- SIPP
- Banking as a Service
- United Kingdom
- Europe
website: https://www.wealthkernel.com
---
