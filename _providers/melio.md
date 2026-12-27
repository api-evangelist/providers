---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://meliopayments.com/'', ''status'': 301, ''note'': ''declared website redirects to https://melio.com/ — a different registrable domain (meliopayments.com -> melio.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for managing bills, vendors, payment methods, and scheduling payments. Supports ACH transfers, check payments, wire transfers, and international payments. Includes webhook support, a sandbox '
  name: Melio Payments API
  slug: melio-payments-api
artifact_total: 7
common:
- group: other
  title: ''
  type: OpenIDConnect
  url: https://meliopayments.com/.well-known/oauth-authorization-server
- group: auth
  href: https://artifacts.apis.io/melio/security/melio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/melio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/melio/security/melio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/melio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meliopayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://meliopayments.com/partners/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/melio-payments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meliopayments/
- group: company
  title: ''
  type: Blog
  url: https://meliopayments.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://meliopayments.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://meliopayments.com/security/
- group: other
  title: ''
  type: X
  url: https://x.com/MelioPayments
- group: commercial
  href: https://artifacts.apis.io/melio/plans/melio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/melio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/melio/rate-limits/melio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/melio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/melio/finops/melio-finops.yml
  title: ''
  type: FinOps
  url: finops/melio-finops.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meliopayments.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meliopayments.com/legal/privacy-policy
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.melio.com/hc/en-us
- group: other
  href: https://artifacts.apis.io/melio/privacy/melio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/melio-privacy-policy.yml
created: '2026-06-13'
description: Melio is a B2B payments platform for small businesses that provides a REST API for managing bills, vendors, payment methods, scheduling payments, and syncing with accounting software including QuickBooks, Xero, and NetSuite. Melio enables software companies to embed bill pay, vendor payments, and invoicing directly inside their products with ACH and card options. Founded in 2018, Melio has processed over $100B in payments for 100,000+ business users and 2M+ vendors.
finops:
- has_sources: false
  method: generated
  name: Melio Finops
  primary_unit: ''
  service_category: ''
  slug: melio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/melio.png
jsonld:
- class_count: 19
  name: Melio Context
  property_count: 1
  slug: melio-context
layout: provider
modified: '2026-06-13'
name: Melio
nav: Providers
network: true
overview: 'Melio is listed with 1 API on the [APIs.io](https://apis.io/) network: Payments API. Tagged areas include B2B Payments, Accounts Payable, Accounts Receivable, Bill Pay, and Vendor Payments.


  The Melio catalog on APIs.io includes 1 JSON-LD context.


  Melio''s developer surface includes documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Melio Plans Pricing
  plan_count: 5
  slug: melio-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Melio Rate Limits
  slug: melio-rate-limits
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    base: 33.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 34.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/melio/melio-2026-06-20T185133.png
security:
- kind: domain-security
  name: Melio Domain Security
  slug: melio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Melio Vulnerability Disclosure
  slug: melio-vulnerability-disclosure
  summary_line: no policy recorded
slug: melio
tags:
- B2B Payments
- Accounts Payable
- Accounts Receivable
- Bill Pay
- Vendor Payments
- ACH
- Fintech
- Small Business
- Embedded Finance
- Payment Processing
website: https://meliopayments.com/
---
