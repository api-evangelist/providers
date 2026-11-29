---
access_model:
  confidence: high
  label: Paid subscription with a free trial; API access requires the order-sync add-on
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans/channable-plans-pricing.yml
  - authentication/channable-authentication.yml
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.channable.com/v1
  baseurl_source: declared
  description: The order_attachments API from Channable — 2 operation(s) for order_attachments.
  name: Channable Order Attachments API
  slug: channable-order-attachments-api
- baseURL: https://api.channable.com/v1
  baseurl_source: declared
  description: The orders API from Channable — 10 operation(s) for orders.
  name: Channable Orders API
  slug: channable-orders-api
- baseURL: https://api.channable.com/v1
  baseurl_source: declared
  description: The returns API from Channable — 5 operation(s) for returns.
  name: Channable Returns API
  slug: channable-returns-api
- baseURL: https://api.channable.com/v1
  baseurl_source: declared
  description: The statistics API from Channable — 2 operation(s) for statistics.
  name: Channable Statistics API
  slug: channable-statistics-api
- baseURL: https://api.channable.com/v1
  baseurl_source: declared
  description: The stock_updates API from Channable — 2 operation(s) for stock_updates.
  name: Channable Stock Updates API
  slug: channable-stock-updates-api
- baseURL: https://api.channable.com/v1
  baseurl_source: declared
  description: The transporters API from Channable — 3 operation(s) for transporters.
  name: Channable Transporters API
  slug: channable-transporters-api
artifact_total: 22
collections:
- collection_type: open
  name: Channable order connection order_attachments API
  slug: open-channable-order-attachments-api
- collection_type: open
  name: Channable order connection order_attachments orders API
  slug: open-channable-orders-api
- collection_type: open
  name: Channable order connection order_attachments returns API
  slug: open-channable-returns-api
- collection_type: open
  name: Channable order connection order_attachments statistics API
  slug: open-channable-statistics-api
- collection_type: open
  name: Channable order connection order_attachments stock_updates API
  slug: open-channable-stock-updates-api
- collection_type: open
  name: Channable order connection order_attachments transporters API
  slug: open-channable-transporters-api
common:
- group: other
  href: https://artifacts.apis.io/channable/capabilities/channable-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/channable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/channable/skills/channable-fulfill-orders.md
  title: ''
  type: AgentSkill
  url: skills/channable-fulfill-orders.md
- group: agent
  href: https://artifacts.apis.io/channable/skills/channable-update-stock.md
  title: ''
  type: AgentSkill
  url: skills/channable-update-stock.md
- group: agent
  href: https://artifacts.apis.io/channable/skills/channable-process-returns.md
  title: ''
  type: AgentSkill
  url: skills/channable-process-returns.md
- group: agent
  href: https://artifacts.apis.io/channable/mcp/channable-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/channable-mcp.yml
- group: other
  href: https://artifacts.apis.io/channable/overlays/channable-order-connection-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/channable-order-connection-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.channable.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.channable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.channable.com/api/v1/
- group: docs
  title: ''
  type: APIReference
  url: https://api.channable.com/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://helpcenter.channable.com/hc/en-us/articles/360011209639-Using-the-Channable-API-for-an-order-connection
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.channable.com/
- group: operate
  title: ''
  type: Support
  url: https://support.channable.com/
- group: company
  title: ''
  type: Blog
  url: https://www.channable.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://helpcenter.channable.com/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.channablestatus.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.channable.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.channable.com/
- group: start
  title: ''
  type: Login
  url: https://app.channable.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.channable.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.channable.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/channable
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/docking-module-engineer-59598931/channable-integration-environement/collection/o2462ca/channable
- group: build
  href: https://artifacts.apis.io/channable/packages/channable-packages.yml
  title: ''
  type: Packages
  url: packages/channable-packages.yml
- group: design
  href: https://artifacts.apis.io/channable/lifecycle/channable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/channable-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/channable/lifecycle/channable-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/channable-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/channable/rate-limits/channable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/channable-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/channable/changelog/channable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/channable-changelog.yml
- group: design
  href: https://artifacts.apis.io/channable/conventions/channable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/channable-conventions.yml
- group: auth
  href: https://artifacts.apis.io/channable/security/channable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/channable-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/channable/llms/channable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/channable-llms.txt
- group: commercial
  href: https://artifacts.apis.io/channable/plans/channable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/channable-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/channable/sandbox/channable-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/channable-sandbox.yml
- group: start
  title: ''
  type: Quickstart
  url: https://helpcenter.channable.com/get-started/getting-started/quickstart-guide.md
- group: design
  href: https://artifacts.apis.io/channable/conformance/channable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/channable-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/channable/terms/channable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/channable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/channable/privacy/channable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/channable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/channable/eligibility/channable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/channable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/channable/ai-preferences/channable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/channable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/channable/data-license/channable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/channable-data-license.yml
created: '2026-07-17'
description: 'Channable is a feed management and marketplace integration platform that helps online retailers, brands, and agencies optimize, distribute, and advertise their product data across more than 2,500 marketing channels, price comparison sites, affiliate networks, and online marketplaces. Beyond feed optimization and PPC ad automation, Channable operates an order-connection layer that synchronizes orders, shipments, stock, and returns between marketplaces and a seller''s ERP, WMS, or e-commerce platform. The Channable order connection API (v1) exposes this layer programmatically: retailers and platform integrators can retrieve orders and returns, post shipment and cancellation updates, push stock/offer updates to every connected marketplace at once, upload order attachments, resolve standardized transporter codes, and pull order statistics. Authentication is a company-level bearer token, requests are rate limited per company with a leaky-bucket policy, and a Channable Sandbox connection
  lets integrators test order flows without touching live marketplaces.'
finops:
- has_sources: true
  method: derived
  name: Channable Finops
  primary_unit: active shop (google merchant center id / domain)
  service_category: ''
  slug: channable-finops
  template: false
image: https://www.channable.com/favicon.ico
layout: provider
modified: '2026-08-13'
name: Channable
nav: Providers
network: true
overview: 'Channable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Order Attachments API, Orders API, Returns API, and 3 more. Tagged areas include Company, Applicative Saas, Feed Management, Marketplace, and E-Commerce.


  The Channable catalog on APIs.io includes 1 Spectral governance ruleset.


  Channable''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, pricing, and 33 more developer resources.'
plans:
- name: Channable Plans Pricing
  plan_count: 6
  slug: channable-plans-pricing
- name: Channable Price Estimates
  plan_count: 0
  slug: channable-price-estimates
random_paper: 14
rate_limits:
- limit_count: 2
  name: Channable Rate Limits
  slug: channable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Channable API Rules
  rule_count: 46
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 7
  slug: channable-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.38
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 67.3
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 55.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/channable/channable-2026-08-17T083552.png
security:
- kind: authentication
  name: Channable Authentication
  slug: channable-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Channable Domain Security
  slug: channable-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Fulfill Channable marketplace orders
  slug: channable-fulfill-orders
- name: Process Channable returns
  slug: channable-process-returns
- name: Update Channable stock and offers
  slug: channable-update-stock
slug: channable
tags:
- Company
- Applicative Saas
- Feed Management
- Marketplace
- E-Commerce
- Product Data
- Order Management
- Advertising
- PPC
- Retail
website: https://www.channable.com/
---
