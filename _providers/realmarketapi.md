---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RealMarketAPI Agentic Access
  operation_count: 2
  slug: realmarketapi-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.realmarketapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Market Data API from RealMarketAPI — 2 operation(s) for market data.
  name: RealMarketAPI Market Data API
  phrasing_intents:
  - id: getHealth
    intent: Check API liveness
    question: Is the Real Market API up and running?
  - id: getAccount
    intent: View my account plan and usage
    question: What plan am I on and how many requests have I used?
  phrasing_ops: 2
  slug: realmarketapi-market-data-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/realmarketapi/agentic-access/realmarketapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realmarketapi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/realmarketapi/plans/realmarketapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/realmarketapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/realmarketapi/rules/realmarketapi-rules.yml
  title: ''
  type: Spectral
  url: rules/realmarketapi-rules.yml
- group: design
  href: https://artifacts.apis.io/realmarketapi/json-ld/realmarketapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/realmarketapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/realmarketapi/vocabulary/realmarketapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/realmarketapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/realmarketapi/data-model/realmarketapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/realmarketapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/realmarketapi/conventions/realmarketapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/realmarketapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/realmarketapi/authentication/realmarketapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realmarketapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/realmarketapi/conformance/realmarketapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realmarketapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/realmarketapi/llms/realmarketapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realmarketapi-llms.txt
- group: auth
  href: https://artifacts.apis.io/realmarketapi/well-known/realmarketapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/realmarketapi-security.txt
- group: agent
  href: https://artifacts.apis.io/realmarketapi/well-known/realmarketapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realmarketapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/realmarketapi/hosts/realmarketapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realmarketapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/realmarketapi/vendors/realmarketapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realmarketapi-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://realmarketapi.com/en-US/trust-center
- group: auth
  title: ''
  type: Security
  url: https://realmarketapi.com/en-US/security
- group: start
  title: ''
  type: Sandbox
  url: https://realmarketapi.com/playground
- group: build
  title: ''
  type: SDKs
  url: https://realmarketapi.com/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://realmarketapi.com/en-US/news
- group: start
  title: ''
  type: Login
  url: https://realmarketapi.com/en-US/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Phideround
- group: start
  title: ''
  type: GettingStarted
  url: https://realmarketapi.com/en-US/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.realmarketapi.com</code
- group: auth
  href: https://artifacts.apis.io/realmarketapi/security/realmarketapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/realmarketapi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/realmarketapi/security/realmarketapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realmarketapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realmarketapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://realmarketapi.com/en-US/docs
- group: docs
  title: ''
  type: APIReference
  url: https://realmarketapi.com/en-US/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://realmarketapi.com/en-US/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realmarketapi.com/en-US/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realmarketapi.com/en-US/privacy
- group: company
  title: ''
  type: Blog
  url: https://realmarketapi.com/en-US/blog
- group: operate
  title: ''
  type: Support
  url: https://realmarketapi.com/en-US/contact
- group: auth
  href: https://artifacts.apis.io/realmarketapi/security/realmarketapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/realmarketapi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/realmarketapi/security/realmarketapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realmarketapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realmarketapi.com/
- group: commercial
  href: https://artifacts.apis.io/realmarketapi/terms/realmarketapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/realmarketapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/realmarketapi/privacy/realmarketapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/realmarketapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/realmarketapi/compliance/realmarketapi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/realmarketapi-compliance.yml
- group: other
  href: https://artifacts.apis.io/realmarketapi/eligibility/realmarketapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/realmarketapi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/realmarketapi/data-license/realmarketapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/realmarketapi-data-license.yml
created: '2026-10-18'
description: RealMarketAPI provides real‑time market data APIs for developers, offering live price feeds, historical data, and analytics tools. Their platform includes a Chrome extension, interactive playground, SDKs, and widgets for seamless integration into fintech applications, trading platforms, and research tools. With comprehensive documentation, pricing plans, and community resources, RealMarketAPI aims to simplify market data access for developers worldwide.
finops:
- has_sources: true
  method: derived
  name: RealMarketAPI Finops
  primary_unit: seat
  service_category: ''
  slug: realmarketapi-finops
  template: false
image: https://realmarketapi.com/images/og-default.jpg
json_schemas:
- name: AccountResponse
  property_count: 5
  slug: realmarketapi-account-response
- name: HealthResponse
  property_count: 2
  slug: realmarketapi-health-response
jsonld:
- class_count: 9
  name: Realmarketapi Context
  property_count: 33
  slug: realmarketapi-context
layout: provider
modified: '2026-10-18'
name: RealMarketAPI
nav: Providers
network: true
overview: 'RealMarketAPI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Market Data API. Tagged areas include Company, Fintech, Market Data, and Real-Time.


  The RealMarketAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RealMarketAPI''s developer surface includes authentication, sandbox, getting-started guide, documentation, API reference, pricing, engineering blog, and 34 more developer resources.'
plans:
- name: RealMarketAPI Plans Pricing
  plan_count: 6
  slug: realmarketapi-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: RealMarketAPI API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: realmarketapi-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 20.6
      score: 37.9
      weight: 0.15
    base: 61.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.79
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 65.1
    discoverability: 76.8
    operational_transparency: 14.3
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 37.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/realmarketapi/realmarketapi-2026-11-03T142033.png
security:
- kind: authentication
  name: RealMarketAPI Authentication
  slug: realmarketapi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RealMarketAPI Domain Security
  slug: realmarketapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RealMarketAPI Vulnerability Disclosure
  slug: realmarketapi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: realmarketapi
tags:
- Company
- Fintech
- Market Data
- Real-Time
website: https://realmarketapi.com/
---
