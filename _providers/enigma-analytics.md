---
access_model:
  confidence: high
  label: Self-serve signup with published list pricing
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://www.enigma.com/pricing
  - plans/enigma-analytics-plans-pricing.yml
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Enigma''s primary programmatic surface: a Relay-style GraphQL API over the business knowledge graph. Query Brand, LegalEntity, OperatingLocation, Address, Person, and Industry entities via connection-b'
  name: Enigma GraphQL API
  slug: enigma-graphql-api
- description: REST endpoint for Know Your Business verification. POST a business name, address, website, TIN and/or person and receive identity matching and compliance validation. The `identify` package returns bas
  name: Enigma KYB REST API
  slug: enigma-kyb-rest-api
- description: REST endpoint for screening persons and organizations against sanctions, PEP and watchlist databases. Accepts a batch of ENTITY searches carrying person_name and/or org_name descriptions and returns m
  name: Enigma Screen API
  slug: enigma-screen-api
- description: Remote Model Context Protocol server for U.S. business intelligence — entity resolution, KYB verification, sanctions and negative-news screening, card-transaction analytics and public-records search —
  name: Enigma MCP Server
  slug: enigma-mcp-server
artifact_total: 20
common:
- group: docs
  href: https://artifacts.apis.io/enigma-analytics/graphql/enigma-analytics-graphql-surface.yml
  title: ''
  type: GraphQL
  url: graphql/enigma-analytics-graphql-surface.yml
- group: company
  title: ''
  type: Website
  url: https://www.enigma.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.enigma.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.enigma.com/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.enigma.com/reference/graphql_api/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.enigma.com/getting_started/enigma_data
- group: start
  title: ''
  type: SignUp
  url: https://console.enigma.com
- group: start
  title: ''
  type: Login
  url: https://console.enigma.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.enigma.com/pricing
- group: commercial
  href: https://artifacts.apis.io/enigma-analytics/plans/enigma-analytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enigma-analytics-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.enigma.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.enigma.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enigma-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.enigma.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enigma.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enigma.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.enigma.com/legal/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.enigma.com/legal/security
- group: auth
  href: https://artifacts.apis.io/enigma-analytics/security/enigma-analytics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/enigma-analytics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/enigma-analytics/security/enigma-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enigma-analytics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/enigma-analytics/security/enigma-analytics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enigma-analytics-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/enigma-analytics/mcp/enigma-analytics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/enigma-analytics-mcp.yml
- group: build
  href: https://artifacts.apis.io/enigma-analytics/mcp/enigma-analytics-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/enigma-analytics-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/enigma-analytics/authentication/enigma-analytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enigma-analytics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/enigma-analytics/scopes/enigma-analytics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/enigma-analytics-scopes.yml
- group: agent
  href: https://artifacts.apis.io/enigma-analytics/well-known/enigma-analytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enigma-analytics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/enigma-analytics/well-known/enigma-analytics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enigma-analytics-security.txt
- group: design
  href: https://artifacts.apis.io/enigma-analytics/conformance/enigma-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enigma-analytics-conformance.yml
- group: design
  href: https://artifacts.apis.io/enigma-analytics/lifecycle/enigma-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/enigma-analytics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/enigma-analytics/conventions/enigma-analytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enigma-analytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/enigma-analytics/data-model/enigma-analytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enigma-analytics-data-model.yml
- group: design
  href: https://artifacts.apis.io/enigma-analytics/errors/enigma-analytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enigma-analytics-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/enigma-analytics/rate-limits/enigma-analytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/enigma-analytics-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/enigma-analytics/sandbox/enigma-analytics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/enigma-analytics-sandbox.yml
- group: build
  href: https://artifacts.apis.io/enigma-analytics/packages/enigma-analytics-packages.yml
  title: ''
  type: Packages
  url: packages/enigma-analytics-packages.yml
- group: agent
  href: https://artifacts.apis.io/enigma-analytics/llms/enigma-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enigma-analytics-llms.txt
- group: agent
  href: https://artifacts.apis.io/enigma-analytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/enigma-analytics/terms/enigma-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enigma-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enigma-analytics/privacy/enigma-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enigma-analytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enigma-analytics/compliance/enigma-analytics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/enigma-analytics-compliance.yml
- group: other
  href: https://artifacts.apis.io/enigma-analytics/eligibility/enigma-analytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enigma-analytics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enigma-analytics/ai-preferences/enigma-analytics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enigma-analytics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/enigma-analytics/data-license/enigma-analytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enigma-analytics-data-license.yml
created: '2026-07-17'
description: Enigma Analytics (Enigma Technologies) operates a knowledge graph of every U.S. business — 100M+ business registrations and 2B+ relationships spanning brands, legal entities, operating locations, addresses, and the people behind them, enriched with 750M+ anonymized cards and 30B+ annual card transactions. Enigma exposes this business identity infrastructure through three developer surfaces — a Relay-style GraphQL API, a KYB REST API, and a sanctions Screen API — plus a hosted Console and an OAuth 2.1 remote MCP server, powering Know Your Business (KYB) onboarding, sanctions and watchlist screening, negative-news and government-archive checks, TIN and SSN verification, card-transaction analytics, and payment underwriting and go-to-market signals for banks, fintechs, and payments platforms. Pricing is published and self-serve, metered in credits at one cent each.
finops:
- has_sources: true
  method: derived
  name: Enigma Analytics Finops
  primary_unit: credits
  service_category: ''
  slug: enigma-analytics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enigma-analytics.png
layout: provider
mcp_servers:
- description: 'Remote MCP server for U.S. business intelligence: entity resolution, KYB verification, sanctions and negative-news screening, card-transaction analytics, and public-records search.'
  name: Enigma Analytics MCP Server
  slug: com-enigma-enigma-mcp
modified: '2026-08-14'
name: Enigma Analytics
nav: Providers
network: true
overview: 'Enigma Analytics is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Data, KYB, Identity Verification, and Compliance.


  Enigma Analytics'' developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 36 more developer resources.'
plans:
- name: Enigma Analytics Plans Pricing
  plan_count: 4
  slug: enigma-analytics-plans-pricing
- name: Enigma Analytics Price Estimates
  plan_count: 0
  slug: enigma-analytics-price-estimates
random_paper: 38
rate_limits:
- limit_count: 12
  name: Enigma Analytics Rate Limits
  slug: enigma-analytics-rate-limits
scopes:
- name: Enigma Analytics Scopes
  scope_count: 1
  slug: enigma-analytics-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 50.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.62
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.0
    catalog_earned_first_party: 24.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 80.0
    operational_transparency: 57.1
  previous_composite: 54.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enigma-analytics/enigma-analytics-2026-07-25T213359.png
security:
- kind: authentication
  name: Enigma Analytics Authentication
  slug: enigma-analytics-authentication
  summary_line: apiKey/oauth2/http · 4 schemes
- kind: domain-security
  name: Enigma Analytics Domain Security
  slug: enigma-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Enigma Analytics Vulnerability Disclosure
  slug: enigma-analytics-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Enigma Analytics Trust Center
  slug: enigma-analytics-trust-center
  summary_line: SOC 2
skill_count: 6
skills:
- name: enigma-graphql
  slug: enigma-analytics-enigma-graphql-published
  url: https://artifacts.apis.io/enigma-analytics/skills/enigma-analytics-enigma-graphql-published.md
- name: enigma-kyb
  slug: enigma-analytics-enigma-kyb-published
  url: https://artifacts.apis.io/enigma-analytics/skills/enigma-analytics-enigma-kyb-published.md
- name: enigma-screen
  slug: enigma-analytics-enigma-screen-published
  url: https://artifacts.apis.io/enigma-analytics/skills/enigma-analytics-enigma-screen-published.md
- name: Verify a business (KYB)
  slug: enigma-analytics-kyb-verification
  url: https://artifacts.apis.io/enigma-analytics/skills/enigma-analytics-kyb-verification.md
- name: Run risk due diligence on a business
  slug: enigma-analytics-risk-due-diligence
  url: https://artifacts.apis.io/enigma-analytics/skills/enigma-analytics-risk-due-diligence.md
- name: Screen and decision a customer
  slug: enigma-analytics-sanctions-screening
  url: https://artifacts.apis.io/enigma-analytics/skills/enigma-analytics-sanctions-screening.md
slug: enigma-analytics
tags:
- Company
- Business Data
- KYB
- Identity Verification
- Compliance
- Sanctions Screening
- GraphQL
- Fintech
- Data Enrichment
- MCP
- Agent Skills
- Payments Risk
website: https://www.enigma.com
---
