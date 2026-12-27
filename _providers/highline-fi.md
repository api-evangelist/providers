---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Highline Agentic Access
  operation_count: 27
  slug: highline-fi-agentic-access
  summary_line: 27 operations · 11 acting
api_count: 1
apis:
- description: The Highline API lets billers, lenders, and platforms verify consumer eligibility for paycheck-deduction payments, present the Highline Link flow to authorize a connection, submit and manage payment r
  name: Highline Pay by Paycheck API
  slug: pay-by-paycheck-api
- baseURL: https://api.highline.co
  baseurl_source: spec
  description: The Auth API from Highline — 2 operation(s) for auth.
  name: Highline Auth API
  slug: highline-fi-auth-api
- baseURL: https://api.highline.co
  baseurl_source: spec
  description: The Companies API from Highline — 1 operation(s) for companies.
  name: Highline Companies API
  slug: highline-fi-companies-api
- baseURL: https://api.highline.co
  baseurl_source: spec
  description: The Connections API from Highline — 2 operation(s) for connections.
  name: Highline Connections API
  slug: highline-fi-connections-api
- baseURL: https://api.highline.co
  baseurl_source: spec
  description: The Employments API from Highline — 1 operation(s) for employments.
  name: Highline Employments API
  slug: highline-fi-employments-api
- baseURL: https://api.highline.co
  baseurl_source: spec
  description: The Payment Requests API from Highline — 4 operation(s) for payment requests.
  name: Highline Payment Requests API
  slug: highline-fi-payment-requests-api
- baseURL: https://api.highline.co
  baseurl_source: spec
  description: The Payments API from Highline — 3 operation(s) for payments.
  name: Highline Payments API
  slug: highline-fi-payments-api
- baseURL: https://api.highline.co
  baseurl_source: spec
  description: The Products API from Highline — 4 operation(s) for products.
  name: Highline Products API
  slug: highline-fi-products-api
- baseURL: https://api.highline.co
  baseurl_source: spec
  description: The Settlements API from Highline — 3 operation(s) for settlements.
  name: Highline Settlements API
  slug: highline-fi-settlements-api
- baseURL: https://api.highline.co
  baseurl_source: spec
  description: The Users API from Highline — 4 operation(s) for users.
  name: Highline Users API
  slug: highline-fi-users-api
artifact_total: 27
collections:
- collection_type: open
  name: Highline Auth API
  slug: open-highline-fi-auth-api
- collection_type: open
  name: Highline Auth Companies API
  slug: open-highline-fi-companies-api
- collection_type: open
  name: Highline Auth Connections API
  slug: open-highline-fi-connections-api
- collection_type: open
  name: Highline Auth Employments API
  slug: open-highline-fi-employments-api
- collection_type: open
  name: Highline Auth Payment Requests API
  slug: open-highline-fi-payment-requests-api
- collection_type: open
  name: Highline Auth Payments API
  slug: open-highline-fi-payments-api
- collection_type: open
  name: Highline Auth Products API
  slug: open-highline-fi-products-api
- collection_type: open
  name: Highline Auth Settlements API
  slug: open-highline-fi-settlements-api
- collection_type: open
  name: Highline Auth Users API
  slug: open-highline-fi-users-api
- collection_type: open
  name: Highline API
  slug: open-highline-fi
common:
- group: other
  href: https://artifacts.apis.io/highline-fi/capabilities/highline-fi-capability-edges.yml
  title: Highline Business Capability Map
  type: CapabilityMap
  url: capabilities/highline-fi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/highline-fi/plans/highline-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/highline-fi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/highline-fi/rate-limits/highline-fi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/highline-fi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/highline-fi/finops/highline-fi-finops.yml
  title: ''
  type: FinOps
  url: finops/highline-fi-finops.yml
- group: agent
  href: https://artifacts.apis.io/highline-fi/agentic-access/highline-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/highline-fi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/highline-fi/security/highline-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highline-fi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/highline-fi/authentication/highline-fi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/highline-fi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://highline.co/
- group: other
  title: ''
  type: Payroll
  url: https://highline.co/payroll/
- group: other
  title: ''
  type: PayrollAndHR
  url: https://highline.co/for-payroll-and-hr-providers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.highline.co/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.highline.co/llms.txt
- group: company
  title: ''
  type: About
  url: https://highline.co/about/
- group: company
  title: ''
  type: Careers
  url: https://highline.co/careers/
- group: operate
  title: ''
  type: Contact
  url: https://highline.co/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/highlineco/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/HighlineCo
- group: company
  title: ''
  type: Blog
  url: https://highline.co/feed/
created: '2026-05-23'
description: Highline is an embedded payment infrastructure company whose Pay by Paycheck product captures funds from a consumer's payroll before they reach the checking account and routes them to billers and lenders. The platform pairs with payroll providers to create a split direct deposit at payroll run time, so designated bills are paid on time and in full, and the remainder is deposited to the consumer's bank as normal. Highline ships an API-first developer experience with hosted documentation at docs.highline.co, a Highline Link client widget, webhook-based notifications, sandbox simulations, daily ACH settlements, and an llms.txt for AI agents. The company is sometimes referenced as highline.fi but operates today at highline.co.
finops:
- has_sources: false
  method: generated
  name: Highline Finops
  primary_unit: ''
  service_category: API
  slug: highline-fi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/highline-fi.png
layout: provider
modified: '2026-05-23'
name: Highline
nav: Providers
network: true
overview: 'Highline publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auth API, Companies API, Connections API, and 7 more. Tagged areas include Embedded Finance, Payroll, Payments, ACH, and Bill Pay.


  The Highline catalog on APIs.io includes 1 Spectral governance ruleset.


  Highline''s developer surface includes authentication, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Highline Plans Pricing
  plan_count: 1
  slug: highline-fi-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Highline Rate Limits
  slug: highline-fi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Highline API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: highline-fi-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 19.5
      score: 6.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 24.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/highline-fi/highline-fi-2026-06-20T182729.png
security:
- kind: authentication
  name: Highline Authentication
  slug: highline-fi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Highline Domain Security
  slug: highline-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: highline-fi
tags:
- Embedded Finance
- Payroll
- Payments
- ACH
- Bill Pay
- Lending
- Direct Deposit
- API-First
- Webhook
- Pay by Paycheck
website: https://highline.co/
---
