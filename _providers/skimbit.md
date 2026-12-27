---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SkimBit Agentic Access
  operation_count: 19
  slug: skimbit-agentic-access
  summary_line: 19 operations
api_count: 3
apis:
- baseURL: https://reporting.skimapis.com
  baseurl_source: declared
  description: The Commissions API from SkimBit — 1 operation(s) for commissions.
  name: SkimBit Commissions API
  slug: skimbit-commissions-api
- baseURL: https://merchants.skimapis.com
  baseurl_source: declared
  description: The Domains API from SkimBit — 1 operation(s) for domains.
  name: SkimBit Domains API
  slug: skimbit-domains-api
- baseURL: https://merchants.skimapis.com
  baseurl_source: declared
  description: The Merchants API from SkimBit — 1 operation(s) for merchants.
  name: SkimBit Merchants API
  slug: skimbit-merchants-api
- baseURL: https://merchants.skimapis.com
  baseurl_source: declared
  description: The Offers API from SkimBit — 1 operation(s) for offers.
  name: SkimBit Offers API
  slug: skimbit-offers-api
- baseURL: https://reporting.skimapis.com
  baseurl_source: declared
  description: The Payments API from SkimBit — 1 operation(s) for payments.
  name: SkimBit Payments API
  slug: skimbit-payments-api
- baseURL: https://products.skimapis.com
  baseurl_source: declared
  description: The Products API from SkimBit — 4 operation(s) for products.
  name: SkimBit Products API
  slug: skimbit-products-api
- baseURL: https://reporting.skimapis.com
  baseurl_source: declared
  description: The Reports API from SkimBit — 8 operation(s) for reports.
  name: SkimBit Reports API
  slug: skimbit-reports-api
- baseURL: https://merchants.skimapis.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Verticals API from SkimBit — 2 operation(s) for verticals.
  name: SkimBit Verticals API
  slug: skimbit-verticals-api
artifact_total: 27
asyncapis:
- description: 'The Skimlinks Data Pipe is the event-level data surface behind the Skimlinks affiliate platform: impressions, clicks, commissions and products purchased, cleaned and exported daily to a customer-owned'
  name: Skimlinks Data Pipe
  slug: skimbit-data-pipe-asyncapi
collections:
- collection_type: open
  name: Skimlinks Merchant Commissions API
  slug: open-skimbit-commissions-api
- collection_type: open
  name: Skimlinks Merchant Commissions Domains API
  slug: open-skimbit-domains-api
- collection_type: open
  name: Skimlinks Merchant Commissions Merchants API
  slug: open-skimbit-merchants-api
- collection_type: open
  name: Skimlinks Merchant Commissions Offers API
  slug: open-skimbit-offers-api
- collection_type: open
  name: Skimlinks Merchant Commissions Payments API
  slug: open-skimbit-payments-api
- collection_type: open
  name: Skimlinks Merchant Commissions Products API
  slug: open-skimbit-products-api
- collection_type: open
  name: Skimlinks Merchant Commissions Reports API
  slug: open-skimbit-reports-api
- collection_type: open
  name: Skimlinks Merchant Commissions Verticals API
  slug: open-skimbit-verticals-api
common:
- group: auth
  href: https://artifacts.apis.io/skimbit/security/skimbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skimbit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skimlinks.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.skimlinks.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.skimlinks.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.skimlinks.com/merchant.html
- group: start
  title: ''
  type: SignUp
  url: https://signup.skimlinks.com/
- group: start
  title: ''
  type: Login
  url: https://hub.skimlinks.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.skimlinks.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.skimlinks.com/insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skimlinks.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skimlinks.com/terms-of-service/
- group: auth
  href: https://artifacts.apis.io/skimbit/authentication/skimbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skimbit-authentication.yml
- group: design
  href: https://artifacts.apis.io/skimbit/conventions/skimbit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skimbit-conventions.yml
- group: operate
  href: https://artifacts.apis.io/skimbit/rate-limits/skimbit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skimbit-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/skimbit/errors/skimbit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skimbit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skimbit/lifecycle/skimbit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skimbit-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/skimbit/lifecycle/skimbit-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skimbit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skimbit/data-model/skimbit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skimbit-data-model.yml
- group: design
  href: https://artifacts.apis.io/skimbit/conformance/skimbit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skimbit-conformance.yml
- group: design
  href: https://artifacts.apis.io/skimbit/components/skimbit-components.yml
  title: ''
  type: Components
  url: components/skimbit-components.yml
- group: agent
  href: https://artifacts.apis.io/skimbit/mcp/skimbit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/skimbit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skimbit/llms/skimbit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skimbit-llms.txt
- group: agent
  href: https://artifacts.apis.io/skimbit/agentic-access/skimbit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skimbit-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/skimbit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/skimbit/overlays/skimbit-merchant-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skimbit-merchant-overlay.yaml
- group: other
  href: https://artifacts.apis.io/skimbit/overlays/skimbit-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skimbit-reporting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/skimbit/overlays/skimbit-product-key-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skimbit-product-key-overlay.yaml
- group: build
  href: https://artifacts.apis.io/skimbit/packages/skimbit-packages.yml
  title: ''
  type: Packages
  url: packages/skimbit-packages.yml
- group: commercial
  href: https://artifacts.apis.io/skimbit/plans/skimbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skimbit-plans-pricing.yml
- group: docs
  href: https://artifacts.apis.io/skimbit/asyncapi/skimbit-data-pipe-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/skimbit-data-pipe-asyncapi.yml
- group: build
  href: https://artifacts.apis.io/skimbit/mcp/skimbit-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skimbit-tool-crosswalk.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.skimlinks.com/data-pipe.html
- group: commercial
  href: https://artifacts.apis.io/skimbit/terms/skimbit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skimbit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skimbit/privacy/skimbit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skimbit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skimbit/eligibility/skimbit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skimbit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/skimbit/data-license/skimbit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skimbit-data-license.yml
created: '2026-07-17'
description: SkimBit Ltd, operating as Skimlinks, is a London-founded content-monetization and affiliate-marketing platform (now part of Taboola) that helps publishers and content creators earn commerce revenue from the products and merchants they mention in editorial content. Skimlinks automatically affiliates outbound merchant links, tracks the resulting clicks and commissions across thousands of affiliate networks and merchant programs, and pays publishers a share of the revenue. For developers, Skimlinks exposes a suite of publisher-facing REST APIs — the Merchant API (merchant programs, domains, verticals and offers), the Reporting API (raw commissions, aggregated performance, trending/purchased products, payment status and deactivated merchants) and the Product Key API (product details, pricing, availability and merchant alternatives across a billion+ product offers) — plus the Skimlinks JavaScript on-page monetization script and a batch Data Pipe delivering event-level clicks, impressions,
  commissions and product-purchase data to cloud storage.
finops:
- has_sources: true
  method: derived
  name: SkimBit Finops
  primary_unit: ''
  service_category: ''
  slug: skimbit-finops
  template: true
image: https://www.skimlinks.com/wp-content/uploads/2025/06/Colour_icon.svg
layout: provider
modified: '2026-08-13'
name: SkimBit
nav: Providers
network: true
overview: 'SkimBit publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Commissions API, Domains API, Merchants API, and 5 more. Tagged areas include Company, Affiliate Marketing, Content Monetization, Commerce, and Publishers.


  The SkimBit catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SkimBit''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, and 30 more developer resources.'
plans:
- name: SkimBit Plans Pricing
  plan_count: 0
  slug: skimbit-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 6
  name: SkimBit Rate Limits
  slug: skimbit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SkimBit API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 1
  slug: skimbit-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.04
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 60.4
    developer_ergonomics: 45.9
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skimbit/skimbit-2026-08-17T081913.png
security:
- kind: authentication
  name: SkimBit Authentication
  slug: skimbit-authentication
  summary_line: apiKey/oauth2-like-client-credentials · 1 scheme
- kind: domain-security
  name: SkimBit Domain Security
  slug: skimbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Discover Skimlinks merchants and offers
  slug: skimbit-discover-merchants-and-offers
  url: https://artifacts.apis.io/skimbit/skills/skimbit-discover-merchants-and-offers.md
- name: Enrich content with Skimlinks Product Key
  slug: skimbit-enrich-content-with-products
  url: https://artifacts.apis.io/skimbit/skills/skimbit-enrich-content-with-products.md
- name: Pull Skimlinks performance and commissions
  slug: skimbit-pull-performance-and-commissions
  url: https://artifacts.apis.io/skimbit/skills/skimbit-pull-performance-and-commissions.md
slug: skimbit
tags:
- Company
- Affiliate Marketing
- Content Monetization
- Commerce
- Publishers
- Advertising
- Retail
- Reporting
- Product
- E-Commerce
website: https://skimlinks.com
---
