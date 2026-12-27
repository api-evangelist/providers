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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Connect point-of-sale software directly to Zeller Terminal hardware to initiate and manage in-person card payments. Delivered through the Zeller Payments SDK (React, React Native, Windows .NET, Androi
  name: Zeller Terminal API
  slug: zeller-terminal-api
- description: Accept payments inside web and mobile apps via Zeller's Online integration. Part of the Zeller Developer Suite; access to full API documentation is by request behind a free developer account.
  name: Zeller Online Payments API
  slug: zeller-online-api
- description: Accept contactless card and mobile-wallet payments on a phone with no separate terminal, integrated through the Zeller Payments SDK. Documentation is gated behind a free Zeller Developer account.
  name: Zeller Tap to Pay API
  slug: zeller-tap-to-pay-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/zeller/security/zeller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeller-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zeller/authentication/zeller-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zeller-authentication.yml
- group: agent
  href: https://artifacts.apis.io/zeller/well-known/zeller-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeller-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zeller/mcp/zeller-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zeller-mcp.yml
- group: build
  href: https://artifacts.apis.io/zeller/packages/zeller-packages.yml
  title: ''
  type: Packages
  url: packages/zeller-packages.yml
- group: build
  href: https://artifacts.apis.io/zeller/packages/zeller-packages.yml
  title: ''
  type: SDKs
  url: packages/zeller-packages.yml
- group: design
  href: https://artifacts.apis.io/zeller/conformance/zeller-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeller-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.myzeller.com/au/security
- group: agent
  href: https://artifacts.apis.io/zeller/llms/zeller-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeller-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.myzeller.com/au
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.myzeller.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.myzeller.com/au/developer-suite
- group: start
  title: ''
  type: SignUp
  url: https://developer.myzeller.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myzeller.com/au/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.myzeller.com/au/blog
- group: operate
  title: ''
  type: Support
  url: https://www.myzeller.com/au/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myzeller.com/au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myzeller.com/au/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/myzeller
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/zeller
- group: commercial
  href: https://artifacts.apis.io/zeller/terms/zeller-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zeller-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zeller/privacy/zeller-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zeller-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zeller/compliance/zeller-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zeller-compliance.yml
- group: other
  href: https://artifacts.apis.io/zeller/eligibility/zeller-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zeller-eligibility.yml
created: '2026-07-24'
description: 'Zeller is a Melbourne-founded Australian payments and business banking company (founded 2020 by former Square Australia executives Ben Pfisterer and Dominic Yap) that gives SMEs an integrated stack of card payment acceptance, a transaction account, a Mastercard debit card, and financial management tools in one place. As a merchant acquirer it processes in-person and online card payments (Visa, Mastercard, eftpos, American Express, JCB, Apple Pay, Google Wallet) across its Zeller Terminal hardware, Tap to Pay on mobile, and online checkout, positioning itself against Square and fellow ASX-adjacent acquirer Tyro. Zeller reached unicorn status on a 2022 Series B. Its API posture is developer-account-gated: the Zeller Developer Suite ships Payments SDKs (React, React Native, Windows .NET, Android, iOS) plus Terminal, Online, and Tap to Pay integration APIs, with reference documentation unlocked only after creating a free developer account. The developer portal authenticates through
  an Auth0 (OAuth2 / OpenID Connect) tenant; no OpenAPI specification is published for anonymous download.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.myzeller.com over HTTP.
  name: Zeller Developer MCP server
  slug: zeller-developer-mcp-server
modified: '2026-07-24'
name: Zeller
nav: Providers
network: true
overview: 'Zeller is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Australia, Payment Gateway, Payment Processing, and Acquiring.


  Zeller''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, support, and 18 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.6
      facet: regulatory
      mean: 19.5
      score: 30.2
      weight: 0.15
    base: 31.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 69.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 33.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeller/zeller-2026-09-02T171559.png
security:
- kind: authentication
  name: Zeller Authentication
  slug: zeller-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Zeller Domain Security
  slug: zeller-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zeller
tags:
- Payments
- Australia
- Payment Gateway
- Payment Processing
- Acquiring
- Merchant Services
- Point-of-Sale
- In-Person Payments
- Tap to Pay
- Small Business
website: https://www.myzeller.com/au
---
