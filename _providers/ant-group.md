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
  band: agent-ready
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Antom (Ant Group Global) AMS REST API for online payments, tokenized and subscription payments, refunds, captures, disputes, payouts and 3-D Secure 2 authentication across global payment methods. RSA2
  name: Antom Payments API (Alipay Merchant Services)
  slug: antom-payments-api-alipay-merchant-services
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://antgroup.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.antom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.antom.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.antom.com/ac/ams/api_fund
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.antom.com/integration_guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alipay
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.alipay.com/global-payments/home
- group: company
  title: Ant Group Newsroom
  type: Blog
  url: https://www.antgroup.com/en/news-media/media-library
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://render.alipay.com/p/f/agreementcenter/antom_privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://render.alipay.com/p/f/agreementcenter/antom_service.html
- group: build
  href: https://artifacts.apis.io/ant-group/packages/ant-group-packages.yml
  title: ''
  type: Packages
  url: packages/ant-group-packages.yml
- group: build
  href: https://artifacts.apis.io/ant-group/packages/ant-group-packages.yml
  title: ''
  type: SDKs
  url: packages/ant-group-packages.yml
- group: auth
  href: https://artifacts.apis.io/ant-group/authentication/ant-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ant-group-authentication.yml
- group: design
  href: https://artifacts.apis.io/ant-group/conventions/ant-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ant-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/ant-group/conventions/ant-group-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ant-group-conventions.yml
- group: start
  href: https://artifacts.apis.io/ant-group/sandbox/ant-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ant-group-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/ant-group/changelog/ant-group-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ant-group-changelog.yml
- group: design
  href: https://artifacts.apis.io/ant-group/conformance/ant-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ant-group-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ant-group/security/ant-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ant-group-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ant-group/well-known/ant-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ant-group-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ant-group/llms/ant-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ant-group-llms.txt
created: '2026-07-17'
description: Ant Group is a Hangzhou-based fintech and technology company, operator of the Alipay digital payment and lifestyle super-app and parent of the Antom global merchant-payment business, the Alipay+ cross-border mobile-payment network, MYbank, and the ZOLOZ digital-identity platform. Its public developer surface is Antom (formerly Alipay Global), whose Alipay Merchant Services (AMS) REST API covers one-time payments, tokenized/auto-debit and subscription payments, refunds, captures, disputes, payouts, and 3-D Secure authentication across hundreds of global payment methods. Antom publishes first-party server SDKs (Java, Python, PHP, Go, .NET), a Web/WAP client SDK, a sandbox with a test dashboard and test wallet, RSA256 request signing, request-scoped idempotency, and dated release notes.
image: https://logo.clearbit.com/antgroup.com
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.antom.com over HTTP.
  name: Ant Group MCP Server
  slug: ant-group
modified: '2026-07-17'
name: Ant Group
nav: Providers
network: true
overview: 'Ant Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Payments, Fintech, and Digital Wallet.


  Ant Group''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, authentication, sandbox, and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 19.5
      score: 16.4
      weight: 0.15
    base: 25.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 24.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ant-group/ant-group-2026-07-25T200357.png
security:
- kind: authentication
  name: Ant Group Authentication
  slug: ant-group-authentication
  summary_line: signature/apiKey · 1 scheme
- kind: domain-security
  name: Ant Group Domain Security
  slug: ant-group-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ant-group
tags:
- Company
- Technology
- Payments
- Fintech
- Digital Wallet
- Cross-Border Payments
- Merchant Services
- Alipay
- Antom
website: https://antgroup.com
---
