---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.openstock.sh
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Checkmate — 1 operation(s) for health.
  name: Checkmate Health API
  slug: checkmate-health-api
- baseURL: https://api.openstock.sh
  baseurl_source: declared
  description: The Merchants API from Checkmate — 2 operation(s) for merchants.
  name: Checkmate Merchants API
  slug: checkmate-merchants-api
- baseURL: https://api.openstock.sh
  baseurl_source: declared
  description: The Shoppers API from Checkmate — 1 operation(s) for shoppers.
  name: Checkmate Shoppers API
  slug: checkmate-shoppers-api
artifact_total: 16
collections:
- collection_type: open
  name: OpenStock Health API
  slug: open-checkmate-health-api
- collection_type: open
  name: OpenStock Health Merchants API
  slug: open-checkmate-merchants-api
- collection_type: open
  name: OpenStock Health Shoppers API
  slug: open-checkmate-shoppers-api
common:
- group: commercial
  href: https://artifacts.apis.io/checkmate/plans/checkmate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkmate-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/checkmate/overlays/checkmate-openstock-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/checkmate-openstock-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://joincheckmate.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openstock.sh
- group: docs
  title: ''
  type: Documentation
  url: https://api.openstock.sh/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.openstock.sh/docs
- group: company
  title: ''
  type: Blog
  url: https://joincheckmate.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@joincheckmate.com
- group: start
  title: ''
  type: SignUp
  url: https://joincheckmate.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joincheckmate.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joincheckmate.com/terms-conditions
- group: auth
  title: ''
  type: Security
  url: https://joincheckmate.com/security
- group: auth
  href: https://artifacts.apis.io/checkmate/security/checkmate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/checkmate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/checkmate/well-known/checkmate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/checkmate-security.txt
- group: agent
  href: https://artifacts.apis.io/checkmate/well-known/checkmate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checkmate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/checkmate/security/checkmate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkmate-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/checkmate/llms/checkmate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkmate-llms.txt
- group: agent
  href: https://artifacts.apis.io/checkmate/mcp/checkmate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/checkmate-mcp.yml
- group: auth
  href: https://artifacts.apis.io/checkmate/authentication/checkmate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkmate-authentication.yml
- group: design
  href: https://artifacts.apis.io/checkmate/errors/checkmate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkmate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/checkmate/conventions/checkmate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkmate-conventions.yml
- group: design
  href: https://artifacts.apis.io/checkmate/conventions/checkmate-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/checkmate-conventions.yml
- group: design
  href: https://artifacts.apis.io/checkmate/conformance/checkmate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/checkmate-conformance.yml
- group: design
  href: https://artifacts.apis.io/checkmate/lifecycle/checkmate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/checkmate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/checkmate/data-model/checkmate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkmate-data-model.yml
- group: agent
  href: https://artifacts.apis.io/checkmate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/checkmate/terms/checkmate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/checkmate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/checkmate/privacy/checkmate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/checkmate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/checkmate/eligibility/checkmate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/checkmate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/checkmate/ai-preferences/checkmate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/checkmate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/checkmate/data-license/checkmate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/checkmate-data-license.yml
created: '2026-07-17'
description: 'Checkmate is a shopping intelligence and data company whose network powers three products: Checkmate for consumers (a browser extension and mobile app that automatically finds the best price and applies working discount codes across 284,000+ merchants for 5M+ monthly shoppers), Mate for brands (AI-powered revenue intelligence), and OpenStock for publishers and agents. OpenStock is a commerce API and Model Context Protocol (MCP) server that exposes the entire Checkmate network through a single endpoint — letting AI agents, shopping copilots, and applications discover merchants, pull live catalogues and offers, generate real merchant-backed discount codes, check availability, and attribute orders. Backed by GV (Google Ventures).'
finops:
- has_sources: true
  method: derived
  name: Checkmate Finops
  primary_unit: attributed revenue
  service_category: ''
  slug: checkmate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/checkmate.png
layout: provider
mcp_servers:
- description: OpenStock by Checkmate — "the world's largest MCP for ecommerce." A single Model Context Protocol server that exposes catalogues, offers, and merchant-backed discount-code generation across the entire
  name: Checkmate MCP Server
  slug: openstock
modified: '2026-07-18'
name: Checkmate
nav: Providers
network: true
overview: 'Checkmate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Merchants API, and Shoppers API. Tagged areas include Company, Consumer, Commerce, E-Commerce, and Shopping.


  The Checkmate catalog on APIs.io includes 1 Spectral governance ruleset.


  Checkmate''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 25 more developer resources.'
plans:
- name: Checkmate Plans Pricing
  plan_count: 8
  slug: checkmate-plans-pricing
- name: Checkmate Price Estimates
  plan_count: 0
  slug: checkmate-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Checkmate API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: checkmate-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.88
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 61.2
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 50.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/checkmate/checkmate-2026-07-25T205130.png
security:
- kind: authentication
  name: Checkmate Authentication
  slug: checkmate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Checkmate Domain Security
  slug: checkmate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Checkmate Vulnerability Disclosure
  slug: checkmate-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Find a merchant and mint a working discount code
  slug: checkmate-find-and-mint-code
  url: https://artifacts.apis.io/checkmate/skills/checkmate-find-and-mint-code.md
- name: Look up a shopper's merchant history
  slug: checkmate-shopper-history
  url: https://artifacts.apis.io/checkmate/skills/checkmate-shopper-history.md
slug: checkmate
tags:
- Company
- Consumer
- Commerce
- E-Commerce
- Shopping
- Discount Codes
- Coupons
- Merchants
- MCP
- Agentic Commerce
- Retail
website: https://joincheckmate.com
---
