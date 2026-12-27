---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.llm-discovery-api.com/functions/v1/llm-discovery/public
  baseurl_source: declared
  conformant_ops: 0
  description: The AI Discovery API from Payem — 1 operation(s) for ai discovery.
  name: Payem AI Discovery API
  slug: payem-ai-discovery-api
- baseURL: https://api.llm-discovery-api.com/functions/v1/llm-discovery/public
  baseurl_source: declared
  description: The Business API from Payem — 1 operation(s) for business.
  name: Payem Business API
  slug: payem-business-api
- baseURL: https://api.llm-discovery-api.com/functions/v1/llm-discovery/public
  baseurl_source: declared
  description: The Categories API from Payem — 1 operation(s) for categories.
  name: Payem Categories API
  slug: payem-categories-api
- baseURL: https://api.llm-discovery-api.com/functions/v1/llm-discovery/public
  baseurl_source: declared
  description: The Faq API from Payem — 1 operation(s) for faq.
  name: Payem Faq API
  slug: payem-faq-api
- baseURL: https://api.llm-discovery-api.com/functions/v1/llm-discovery/public
  baseurl_source: declared
  description: The Qa API from Payem — 5 operation(s) for qa.
  name: Payem Qa API
  slug: payem-qa-api
- baseURL: https://api.llm-discovery-api.com/functions/v1/llm-discovery/public
  baseurl_source: declared
  conformant_ops: 0
  description: The Search API from Payem — 1 operation(s) for search.
  name: Payem Search API
  slug: payem-search-api
- baseURL: https://api.llm-discovery-api.com/functions/v1/llm-discovery/public
  baseurl_source: declared
  description: The Testimonials API from Payem — 1 operation(s) for testimonials.
  name: Payem Testimonials API
  slug: payem-testimonials-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/payem/rate-limits/payem-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payem-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/payem/overlays/payem-ai-discovery-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/payem-ai-discovery-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/payem/mcp/payem-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/payem-mcp.yml
- group: auth
  href: https://artifacts.apis.io/payem/security/payem-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/payem-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.payem.co/
- group: company
  title: ''
  type: Blog
  url: https://www.payem.co/blog
- group: operate
  title: ''
  type: Support
  url: https://www.payem.co/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.payem.co/faq
- group: start
  title: ''
  type: Login
  url: https://app.payemcard.com/login
- group: start
  title: ''
  type: SignUp
  url: https://www.payem.co/lp/personalized-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.payem.co/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.payem.co/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.payem.co/legal/security-and-compliance
- group: build
  title: ''
  type: Integrations
  url: https://www.payem.co/product/integrations
- group: agent
  href: https://artifacts.apis.io/payem/well-known/payem-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payem-well-known.yml
- group: agent
  href: https://artifacts.apis.io/payem/llms/payem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payem-llms.txt
- group: design
  href: https://artifacts.apis.io/payem/conformance/payem-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payem-conformance.yml
- group: design
  href: https://artifacts.apis.io/payem/lifecycle/payem-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payem-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/payem/security/payem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payem-domain-security.yml
- group: build
  href: https://artifacts.apis.io/payem/packages/payem-packages.yml
  title: ''
  type: Packages
  url: packages/payem-packages.yml
- group: commercial
  href: https://artifacts.apis.io/payem/plans/payem-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payem-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/payem/terms/payem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payem/privacy/payem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payem-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payem/compliance/payem-compliance.yml
  title: ''
  type: Attestations
  url: compliance/payem-compliance.yml
- group: other
  href: https://artifacts.apis.io/payem/eligibility/payem-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payem-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/payem/ai-preferences/payem-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/payem-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/payem/data-license/payem-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/payem-data-license.yml
created: '2026-08-26'
description: PayEm is a global spend management and procurement platform that automates the request-to-reconciliation process for finance, procurement, HR and operations teams. The product covers intake requests and agile approval workflows, virtual and physical corporate cards (including an American Express program), AP automation with AI/OCR invoice processing, purchase-order creation and matching, vendor onboarding, budget control, expense tracking, multi-subsidiary management, cross-border payments, real-time reconciliation and an audit trail, with native connectors into NetSuite, QuickBooks Online, Priority ERP, Xero, HRIS systems, TravelPerk and Slack. Founded in 2019 and operating from San Francisco and Tel Aviv, PayEm holds SOC 1 and SOC 2 Type II attestations audited by EY. PayEm publishes no public developer program - no developer portal, API reference, SDK, webhook catalog or machine-readable product contract is reachable without a sales conversation. The only machine-readable
  contract served from payem.co is an AI-discovery content API operated on PayEm's behalf by LightSite.ai, linked from PayEm's own robots.txt and reachable via a 308 from https://www.payem.co/.well-known/openapi.json.
finops:
- has_sources: true
  method: derived
  name: Payem Finops
  primary_unit: ''
  service_category: ''
  slug: payem-finops
  template: true
image: https://www.payem.co/icon.svg
jsonld:
- class_count: 0
  name: Payem Organization Context
  property_count: 0
  slug: payem-organization
layout: provider
modified: '2026-08-26'
name: Payem
nav: Providers
network: true
overview: 'Payem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AI Discovery API, Business API, Categories API, and 4 more. Tagged areas include Company, Spend Management, Procurement, Accounts Payable, and Corporate Cards.


  The Payem catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Payem''s developer surface includes engineering blog, support, signup flow, and 24 more developer resources.'
plans:
- name: Payem Plans Pricing
  plan_count: 0
  slug: payem-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Payem Rate Limits
  slug: payem-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Payem API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: payem-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    base: 44.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.58
  coverage:
    artifact_dirs: 34
    catalog_earned: 54.5
    catalog_earned_first_party: 8.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 59.6
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 44.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/payem/payem-2026-09-02T150919.png
security:
- kind: authentication
  name: Payem Authentication
  slug: payem-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Payem Domain Security
  slug: payem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Payem Trust Center
  slug: payem-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, GDPR, CCPA
slug: payem
tags:
- Company
- Spend Management
- Procurement
- Accounts Payable
- Corporate Cards
- Expense Management
- Financial Operations
- Invoice Processing
- Fintech
- ERP Integration
website: https://www.payem.co/
---
