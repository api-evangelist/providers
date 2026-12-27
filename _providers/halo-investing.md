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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://haloinvesting.com/
- group: company
  title: ''
  type: About
  url: https://haloinvesting.com/about/
- group: company
  title: ''
  type: Blog
  url: https://haloinvesting.com/journal/
- group: company
  title: ''
  type: BlogRSS
  url: https://haloinvesting.com/feed/
- group: start
  title: ''
  type: Login
  url: https://notes.haloinvesting.com/logon
- group: start
  title: ''
  type: SignUp
  url: https://haloinvesting.com/request-access/
- group: operate
  title: ''
  type: Contact
  url: https://haloinvesting.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://haloinvesting.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haloinvesting.com/privacy-policy/
- group: commercial
  title: Important Disclosures (legal terms)
  type: TermsOfService
  url: https://haloinvesting.com/important-disclosures/
- group: auth
  title: Regulatory disclosures — Reg BI, Form CRS, FINRA/SIPC, BrokerCheck
  type: Compliance
  url: https://haloinvesting.com/important-disclosures/
- group: other
  title: ''
  type: BusinessContinuity
  url: https://haloinvesting.com/bcp/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/halo-investing-inc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HaloInvesting
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@haloinvesting
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/halo-investing_stock/
- group: design
  href: https://artifacts.apis.io/halo-investing/conformance/halo-investing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halo-investing-conformance.yml
- group: auth
  href: https://artifacts.apis.io/halo-investing/security/halo-investing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halo-investing-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/halo-investing/llms/halo-investing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/halo-investing-llms.txt
- group: commercial
  href: https://artifacts.apis.io/halo-investing/terms/halo-investing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halo-investing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halo-investing/privacy/halo-investing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/halo-investing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/halo-investing/eligibility/halo-investing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/halo-investing-eligibility.yml
created: '2026-08-04'
description: Halo Investing is a Chicago-based financial technology company that operates a marketplace for "protective investments" — structured notes, multi-manager structured note SMAs, buffered ETFs, annuities and insurance — connecting financial advisors, RIAs and financial institutions with more than 40 global banking and insurance issuers. Founded in 2015 by Biju Kulathakal and Jason Barsema, the platform lets advisors analyze, customize, price, execute and then monitor outcome-based products from a single dashboard, with tools such as the Aura portfolio simulator and an asset allocation framework for structured notes. Halo reports more than $45.5B in transactions since 2015 and employs 100+ people. Its affiliate Halo Securities LLC is an SEC-registered broker-dealer and a member of FINRA/SIPC, acting as distributor and selling agent for structured note products. The advisor platform at notes.haloinvesting.com is entirely authenticated behind a login. As of this profiling pass Halo
  Investing publishes no public developer portal, API documentation, OpenAPI/AsyncAPI/GraphQL contract, SDK, CLI, MCP server or A2A agent card; advisor-side API integration is offered through the third-party Schwab OpenView Gateway rather than a Halo-published API.
image: https://haloinvesting.com/wp-content/uploads/2023/06/Halo-Logo-Sapphire-Header.png
layout: provider
modified: '2026-08-04'
name: Halo Investing
nav: Providers
network: true
overview: 'Halo Investing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, WealthTech, and Investing.


  Halo Investing''s developer surface includes engineering blog, signup flow, YouTube channel, and 19 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 16.6
      score: 17.0
      weight: 0.15
    base: 14.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.0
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/halo-investing/halo-investing-2026-08-07T165925.png
security:
- kind: domain-security
  name: Halo Investing Domain Security
  slug: halo-investing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: halo-investing
tags:
- Company
- Financial Services
- Fintech
- WealthTech
- Investing
- Structured Notes
- Annuities
- Insurance
- Broker-Dealer
- Capital Markets
- Wealth Management
website: https://haloinvesting.com/
---
