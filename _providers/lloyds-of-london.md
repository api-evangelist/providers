---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    openapi_examples: documented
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Market API for electronic placement in the London subscription market — create submissions and submission versions, upload Market Reform Contract and quote documents, add carriers and underwriters to '
  name: Lloyd's Placing API - Submission and Quote v1
  slug: lloyds-placing-api-submission-and-quote
- description: Second Placing API listed in the Lloyd's API catalogue, described by Lloyd's as "Finalise Placings, Bind Risks, Sign Transactions" — the BIND verb of the insurance lifecycle for the London subscriptio
  name: Lloyd's Placing API - Firm Order
  slug: lloyds-placing-api-firm-order
- description: Third API listed in the Lloyd's API catalogue, described by Lloyd's as "Submit Risk, Premium and Claims details for Delegated Authority Placements" — the delegated authority reporting path that carrie
  name: Lloyd's RPAC API (Risk, Premium and Claims)
  slug: lloyds-rpac-api
- description: 'Lloyd''s catastrophe event reference data served from the London Market API Gateway — the market''s canonical codes for aggregating losses to a named catastrophe (e.g. 17E "Typhoon Hato, 20 August 2017 '
  name: Lloyd's Catastrophe Codes API v1
  slug: lloyds-catastrophe-codes-api
artifact_total: 30
common:
- group: auth
  href: https://artifacts.apis.io/lloyds-of-london/security/lloyds-of-london-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lloyds-of-london-vulnerability-disclosure.yml
- group: auth
  title: Responsible Disclosure Programme
  type: Security
  url: https://www.lloyds.com/security-reports
- group: auth
  href: https://artifacts.apis.io/lloyds-of-london/well-known/lloyds-of-london-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lloyds-of-london-security.txt
- group: auth
  href: https://artifacts.apis.io/lloyds-of-london/security/lloyds-of-london-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lloyds-of-london-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lloyds-of-london/well-known/lloyds-of-london-well-known.yml
  title: Well-known discovery surface
  type: WellKnown
  url: well-known/lloyds-of-london-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lloyds-of-london/authentication/lloyds-of-london-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lloyds-of-london-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lloyds-of-london/scopes/lloyds-of-london-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lloyds-of-london-scopes.yml
- group: design
  href: https://artifacts.apis.io/lloyds-of-london/conventions/lloyds-of-london-conventions.yml
  title: Lloyd's Base API Standard as structured conventions
  type: Conventions
  url: conventions/lloyds-of-london-conventions.yml
- group: design
  href: https://artifacts.apis.io/lloyds-of-london/errors/lloyds-of-london-error-codes.yml
  title: Placing API error-code registry
  type: ErrorCatalog
  url: errors/lloyds-of-london-error-codes.yml
- group: build
  href: https://artifacts.apis.io/lloyds-of-london/examples/_index.yml
  title: Published request/response examples
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/lloyds-of-london/data-model/lloyds-of-london-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lloyds-of-london-data-model.yml
- group: design
  href: https://artifacts.apis.io/lloyds-of-london/lifecycle/lloyds-of-london-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lloyds-of-london-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lloyds-of-london/changelog/lloyds-of-london-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lloyds-of-london-changelog.yml
- group: design
  href: https://artifacts.apis.io/lloyds-of-london/conformance/lloyds-of-london-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lloyds-of-london-conformance.yml
- group: start
  href: https://artifacts.apis.io/lloyds-of-london/sandbox/lloyds-of-london-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lloyds-of-london-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/lloyds-of-london/llms/lloyds-of-london-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lloyds-of-london-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.lloyds.com/
- group: operate
  title: Contact Lloyd's
  type: Support
  url: https://www.lloyds.com/contact-us
- group: company
  title: News and Insights
  type: Blog
  url: https://www.lloyds.com/news-and-insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lloyds.com/help/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lloyds.com/help/privacy
- group: docs
  title: Requirements and Standards
  type: Documentation
  url: https://www.lloyds.com/market-resources/requirements-and-standards
- group: docs
  title: Core Data Record
  type: Documentation
  url: https://www.lloyds.com/market-resources/requirements-and-standards/core-data-record
- group: docs
  title: Coverholder and Delegated Claims Reporting Standards
  type: Documentation
  url: https://www.lloyds.com/market-resources/delegated-authorities/market-knowledge/reporting-standards
- group: docs
  title: ACORD Membership for Coverholders
  type: Documentation
  url: https://www.lloyds.com/insights/news/lloyds-provides-acord-membership-for-all-coverholders
- group: build
  title: Lloyd's Digital
  type: GitHubOrganization
  url: https://github.com/lloydsdigital
- group: build
  title: Lloyd's Market Community
  type: GitHubOrganization
  url: https://github.com/LloydsOfLondon
- group: commercial
  href: https://artifacts.apis.io/lloyds-of-london/terms/lloyds-of-london-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lloyds-of-london-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lloyds-of-london/privacy/lloyds-of-london-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lloyds-of-london-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lloyds-of-london/eligibility/lloyds-of-london-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lloyds-of-london-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lloyds-of-london/ai-preferences/lloyds-of-london-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lloyds-of-london-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lloyds-of-london/data-license/lloyds-of-london-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lloyds-of-london-data-license.yml
created: '2026-07-25'
description: 'Lloyd''s of London is the world''s specialist insurance and reinsurance market, operating as a regulated marketplace rather than as a carrier: the Corporation of Lloyd''s oversees syndicates, managing agents, brokers and coverholders who underwrite property, casualty, marine, aviation, energy, cyber, political risk and reinsurance business on a subscription basis from its home market in the United Kingdom. Its API posture reflects that role. Lloyd''s is a standards and market-infrastructure publisher first — the Core Data Record (CDR), the Market Reform Contract (MRC), coverholder and delegated claims reporting standards, and Blueprint Two digital processing requirements — and its technical surface is aimed at brokers, syndicates and market vendors, not at outside developers. Lloyd''s ran a public API Development Portal at developer.lloyds.com (the "API Factory", BETA from June 2020) that published a Base API Standard and a catalogue of three market APIs: Placing — Submission
  and Quote, Placing — Firm Order, and RPAC for delegated authority risk, premium and claims. That portal now redirects to www.lloyds.com and no replacement self-serve developer portal is published. Production access to the underlying London Market API gateway (https://api.londonmarketgroup.co.uk) has always been partner-gated: an organisation must be onboarded to LIMOSS Common Services, registered in the Common Services Azure Active Directory tenant, and register an X.509 certificate before it can call anything. There is no public, self-serve Lloyd''s API, no public sandbox and no public downloadable specification reachable today — the honest record for this market body is documentation-and-standards-first. What Lloyd''s does still operate, verified by live probe, is a genuine gated API estate: three isolated gateway environments (Sandbox, PreProd, Production), an OpenID Connect discovery document and JWKS published on each, and a routed Catastrophe Codes v1 endpoint whose unauthenticated
  /health meta resource answers 200 while its data resources return 401 "Client certificate is missing". Its most reusable public artifact is the Lloyd''s Base API Standard — a normative RFC 2119 document fixing the resource model, query grammar, collection and error envelopes, versioning compatibility rules and the dual mutual-TLS + JWT security model for every API published to the market.'
examples:
- key_count: 3
  name: Lloyd's of London Catastrophecodes Collection
  slug: lloyds-of-london-catastrophecodes-collection
- key_count: 6
  name: Lloyd's of London Catastrophecodes Singleton
  slug: lloyds-of-london-catastrophecodes-singleton
- key_count: 2
  name: Lloyd's of London Error Document
  slug: lloyds-of-london-error-document
- key_count: 1
  name: Lloyd's of London Identity Document
  slug: lloyds-of-london-identity-document
- key_count: 3
  name: Lloyd's of London Placing Brokerdepartment Collection
  slug: lloyds-of-london-placing-brokerdepartment-collection
- key_count: 3
  name: Lloyd's of London Placing Submission Collection
  slug: lloyds-of-london-placing-submission-collection
- key_count: 22
  name: Lloyd's of London Placing Submission Get
  slug: lloyds-of-london-placing-submission-get
- key_count: 18
  name: Lloyd's of London Placing Submission Post Request
  slug: lloyds-of-london-placing-submission-post-request
- key_count: 21
  name: Lloyd's of London Placing Submission Post Response
  slug: lloyds-of-london-placing-submission-post-response
- key_count: 16
  name: Lloyd's of London Placing Submission Put Request
  slug: lloyds-of-london-placing-submission-put-request
- key_count: 21
  name: Lloyd's of London Placing Submission Put Response
  slug: lloyds-of-london-placing-submission-put-response
- key_count: 9
  name: Lloyd's of London Placing Submissiondialogue Quote Request
  slug: lloyds-of-london-placing-submissiondialogue-quote-request
- key_count: 18
  name: Lloyd's of London Placing Submissiondialogue Quote Response
  slug: lloyds-of-london-placing-submissiondialogue-quote-response
- key_count: 7
  name: Lloyd's of London Placing Submissiondialogue Rfq Request
  slug: lloyds-of-london-placing-submissiondialogue-rfq-request
- key_count: 16
  name: Lloyd's of London Placing Submissiondialogue Rfq Response
  slug: lloyds-of-london-placing-submissiondialogue-rfq-response
- key_count: 3
  name: Lloyd's of London Placing Submissiondocument Collection
  slug: lloyds-of-london-placing-submissiondocument-collection
- key_count: 9
  name: Lloyd's of London Placing Submissiondocument Post Request
  slug: lloyds-of-london-placing-submissiondocument-post-request
- key_count: 14
  name: Lloyd's of London Placing Submissiondocument Post Response
  slug: lloyds-of-london-placing-submissiondocument-post-response
- key_count: 5
  name: Lloyd's of London Placing Submissionunderwriter Post Request
  slug: lloyds-of-london-placing-submissionunderwriter-post-request
- key_count: 29
  name: Lloyd's of London Placing Submissionunderwriter Post Response
  slug: lloyds-of-london-placing-submissionunderwriter-post-response
- key_count: 3
  name: Lloyd's of London Placing Underwriterorganisation Collection
  slug: lloyds-of-london-placing-underwriterorganisation-collection
- key_count: 2
  name: Lloyd's of London Version Document
  slug: lloyds-of-london-version-document
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Lloyd's of London
nav: Providers
network: true
overview: 'Lloyd''s of London is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Reinsurance, Specialty Insurance, and London Market.


  Lloyd''s of London''s developer surface includes authentication, code examples, changelog, sandbox, support, engineering blog, documentation, and 25 more developer resources.'
random_paper: 16
scopes:
- name: Lloyd's of London Scopes
  scope_count: 1
  slug: lloyds-of-london-scopes
  summary_line: 1 scope · authorizationCode/on-behalf-of
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 16.6
      score: 36.2
      weight: 0.15
    base: 30.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 41.9
    discoverability: 80.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 33.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lloyds-of-london/lloyds-of-london-2026-07-25T225413.png
security:
- kind: authentication
  name: Lloyd's of London Authentication
  slug: lloyds-of-london-authentication
  summary_line: mutualTLS/oauth2/openIdConnect/http · 4 schemes
- kind: domain-security
  name: Lloyd's of London Domain Security
  slug: lloyds-of-london-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Lloyd's of London Vulnerability Disclosure
  slug: lloyds-of-london-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: lloyds-of-london
tags:
- Insurance
- United Kingdom
- Reinsurance
- Specialty Insurance
- London Market
- Underwriting
- Claims
- Delegated Authority
- Brokerage
- Market Infrastructure
- Standards
- ACORD
website: https://www.lloyds.com/
---
