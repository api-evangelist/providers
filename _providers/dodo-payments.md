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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Dodo Payments Agentic Access
  operation_count: 49
  slug: dodo-payments-agentic-access
  summary_line: 49 operations · 24 acting
api_count: 1
apis:
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Checkout Sessions API from Dodo Payments — 2 operation(s) for checkout sessions.
  name: Dodo Payments Checkout Sessions API
  slug: dodo-payments-checkout-sessions-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Customers API from Dodo Payments — 3 operation(s) for customers.
  name: Dodo Payments Customers API
  slug: dodo-payments-customers-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Discounts API from Dodo Payments — 2 operation(s) for discounts.
  name: Dodo Payments Discounts API
  slug: dodo-payments-discounts-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Disputes API from Dodo Payments — 2 operation(s) for disputes.
  name: Dodo Payments Disputes API
  slug: dodo-payments-disputes-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The License Keys API from Dodo Payments — 2 operation(s) for license keys.
  name: Dodo Payments License Keys API
  slug: dodo-payments-license-keys-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Licenses API from Dodo Payments — 3 operation(s) for licenses.
  name: Dodo Payments Licenses API
  slug: dodo-payments-licenses-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Payments API from Dodo Payments — 4 operation(s) for payments.
  name: Dodo Payments API
  slug: dodo-payments-payments-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Payouts API from Dodo Payments — 1 operation(s) for payouts.
  name: Dodo Payments Payouts API
  slug: dodo-payments-payouts-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Products API from Dodo Payments — 4 operation(s) for products.
  name: Dodo Payments Products API
  slug: dodo-payments-products-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Refunds API from Dodo Payments — 2 operation(s) for refunds.
  name: Dodo Payments Refunds API
  slug: dodo-payments-refunds-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Subscriptions API from Dodo Payments — 4 operation(s) for subscriptions.
  name: Dodo Payments Subscriptions API
  slug: dodo-payments-subscriptions-api
- baseURL: https://live.dodopayments.com
  baseurl_source: declared
  description: The Webhooks API from Dodo Payments — 4 operation(s) for webhooks.
  name: Dodo Payments Webhooks API
  slug: dodo-payments-webhooks-api
artifact_total: 34
collections:
- collection_type: open
  name: Dodo Payments Checkout Sessions API
  slug: open-dodo-payments-checkout-sessions-api
- collection_type: open
  name: Dodo Payments Checkout Sessions Customers API
  slug: open-dodo-payments-customers-api
- collection_type: open
  name: Dodo Payments Checkout Sessions Discounts API
  slug: open-dodo-payments-discounts-api
- collection_type: open
  name: Dodo Payments Checkout Sessions Disputes API
  slug: open-dodo-payments-disputes-api
- collection_type: open
  name: Dodo Payments Checkout Sessions License Keys API
  slug: open-dodo-payments-license-keys-api
- collection_type: open
  name: Dodo Payments Checkout Sessions Licenses API
  slug: open-dodo-payments-licenses-api
- collection_type: open
  name: Dodo Checkout Sessions Payments API
  slug: open-dodo-payments-payments-api
- collection_type: open
  name: Dodo Payments Checkout Sessions Payouts API
  slug: open-dodo-payments-payouts-api
- collection_type: open
  name: Dodo Payments Checkout Sessions Products API
  slug: open-dodo-payments-products-api
- collection_type: open
  name: Dodo Payments Checkout Sessions Refunds API
  slug: open-dodo-payments-refunds-api
- collection_type: open
  name: Dodo Payments Checkout Sessions Subscriptions API
  slug: open-dodo-payments-subscriptions-api
- collection_type: open
  name: Dodo Payments Checkout Sessions Webhooks API
  slug: open-dodo-payments-webhooks-api
- collection_type: open
  name: Dodo Payments API
  slug: open-dodo-payments
common:
- group: other
  href: https://artifacts.apis.io/dodo-payments/capabilities/dodo-payments-capability-edges.yml
  title: Dodo Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/dodo-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dodo-payments/agentic-access/dodo-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dodo-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dodo-payments/security/dodo-payments-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dodo-payments-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dodo-payments/security/dodo-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dodo-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dodo-payments/authentication/dodo-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dodo-payments-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dodopayments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dodopayments
- group: company
  title: ''
  type: Website
  url: https://dodopayments.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dodopayments.com
- group: commercial
  href: https://artifacts.apis.io/dodo-payments/plans/dodo-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dodo-payments-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dodo-payments/rate-limits/dodo-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dodo-payments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dodo-payments/finops/dodo-payments-finops.yml
  title: ''
  type: FinOps
  url: finops/dodo-payments-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dodopayments.com/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dodopayments/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dodopayments/dodo-agent-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dodopayments.com/.well-known/agent-skills/index.json
created: '2026-06-21'
description: Dodo Payments is a merchant-of-record (MoR) payments platform for global digital businesses. Its REST API handles one-time payments, subscriptions, checkout sessions, customers, products, discounts, license keys, payouts, refunds, disputes, and webhooks, while Dodo acts as the seller of record and calculates, collects, and remits sales tax, VAT, and GST across 190+ jurisdictions.
finops:
- has_sources: true
  method: generated
  name: Dodo Payments Finops
  primary_unit: ''
  service_category: Payments and Commerce
  slug: dodo-payments-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dodo-payments.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dodopayments.com over HTTP.
  name: Dodo Payments MCP Server
  slug: dodo-payments
modified: '2026-09-16'
name: Dodo Payments
nav: Providers
network: true
overview: 'Dodo Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Checkout Sessions API, Customers API, Discounts API, and 9 more. Tagged areas include Payments, Merchant of Record, Subscription, Billing, and Global Commerce.


  The Dodo Payments catalog on APIs.io includes 1 Spectral governance ruleset.


  Dodo Payments'' developer surface includes authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Dodo Payments Plans Pricing
  plan_count: 3
  slug: dodo-payments-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Dodo Payments Rate Limits
  slug: dodo-payments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Dodo Payments API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 3
  slug: dodo-payments-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 19.5
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.52
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dodo-payments/dodo-payments-2026-07-25T212230.png
security:
- kind: authentication
  name: Dodo Payments Authentication
  slug: dodo-payments-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dodo Payments Domain Security
  slug: dodo-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dodo Payments Vulnerability Disclosure
  slug: dodo-payments-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dodo-payments
tags:
- Payments
- Merchant of Record
- Subscription
- Billing
- Global Commerce
website: https://dodopayments.com
---
