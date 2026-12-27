---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful API for Prosper investors and third-party agents to view account information, search active loan listings, place orders to purchase Notes, and retrieve owned Notes, invested loans, and loan pa
  name: Prosper Investor API
  slug: prosper-investor-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.prosper.com/feed
- group: company
  title: ''
  type: Website
  url: https://www.prosper.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.prosper.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.prosper.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.prosper.com/docs/investor/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.prosper.com/docs/investor/
- group: operate
  title: ''
  type: Support
  url: https://developers.prosper.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.prosper.com/
- group: company
  title: ''
  type: Blog
  url: https://www.prosper.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.prosper.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prosper.com/loans/rates-and-fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prosper.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prosper.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/prosper/authentication/prosper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prosper-authentication.yml
- group: auth
  title: ''
  type: OAuth
  url: https://www.prosper.com/oauth
- group: start
  href: https://artifacts.apis.io/prosper/sandbox/prosper-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prosper-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/prosper/security/prosper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosper-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/prosper/well-known/prosper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prosper-well-known.yml
- group: build
  href: https://artifacts.apis.io/prosper/packages/prosper-packages.yml
  title: ''
  type: Packages
  url: packages/prosper-packages.yml
- group: agent
  href: https://artifacts.apis.io/prosper/llms/prosper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prosper-llms.txt
- group: agent
  href: https://artifacts.apis.io/prosper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/prosper/terms/prosper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prosper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prosper/privacy/prosper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prosper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prosper/eligibility/prosper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prosper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prosper/ai-preferences/prosper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prosper-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prosper/data-license/prosper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prosper-data-license.yml
created: '2026-07-17'
description: Prosper Marketplace operates one of the largest peer-to-peer (marketplace) lending platforms in the United States, matching individual and institutional investors with consumers seeking personal loans, and also offering a HELOC and a credit-card product. For investors, Prosper publishes a RESTful Investor API that lets individual, institutional, and third-party agents connect directly to the platform to view account balances, search active loan listings, place orders (bids) to purchase Notes, and track owned Notes, loans, and payments. The API uses OAuth 2.0 over SSL with comprehensive filtering and sorting, and offers a sandbox environment for integration testing. This profile was surfaced as a portfolio company of Emergence Capital, IVP, and QED Investors and enriched from Prosper's public developer documentation.
image: https://www.prosper.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Prosper
nav: Providers
network: true
overview: 'Prosper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Peer-to-Peer Lending, and Marketplace Lending.


  Prosper''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 19 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.63
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 30.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prosper/prosper-2026-09-02T152212.png
security:
- kind: authentication
  name: Prosper Authentication
  slug: prosper-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: Prosper Domain Security
  slug: prosper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Search listings and place an investment order
  slug: prosper-search-and-invest
  url: https://artifacts.apis.io/prosper/skills/prosper-search-and-invest.md
- name: Track invested Notes, loans, and payments
  slug: prosper-track-portfolio
  url: https://artifacts.apis.io/prosper/skills/prosper-track-portfolio.md
slug: prosper
tags:
- Company
- Fintech
- Lending
- Peer-to-Peer Lending
- Marketplace Lending
- Investing
- Personal Loans
- Consumer Credit
- Financial Services
website: https://www.prosper.com
---
