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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Churnkey Agentic Access
  operation_count: 9
  slug: churnkey-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 1
apis:
- description: Client-side embed surface for personalized Cancel Flows. The JavaScript SDK is initialized with window.churnkey.init(), passing an appId, customerId, subscriptionId, provider, and a server-computed HM
  name: Churnkey Cancel Flow Embed
  slug: churnkey-cancel-flow-embed
- description: Reactivation (win-back) campaigns that re-engage churned or paused customers with targeted offers. Reactivations are a documented Churnkey product, but a dedicated public REST endpoint set is not publ
  name: Churnkey Reactivation API
  slug: churnkey-reactivation-api
- baseURL: https://api.churnkey.co/v1/data
  baseurl_source: declared
  description: Billing-contact management for Failed Payment Recovery.
  name: Churnkey Billing Contacts API
  slug: churnkey-billing-contacts-api
- baseURL: https://api.churnkey.co/v1/data
  baseurl_source: declared
  description: Customer and B2B user attribute updates.
  name: Churnkey Customers API
  slug: churnkey-customers-api
- baseURL: https://api.churnkey.co/v1/data
  baseurl_source: declared
  description: GDPR access and deletion requests (Data API).
  name: Churnkey Data Subject Requests API
  slug: churnkey-data-subject-requests-api
- baseURL: https://api.churnkey.co/v1/data
  baseurl_source: declared
  description: Customer event tracking and passive data enrichment.
  name: Churnkey Events API
  slug: churnkey-events-api
- baseURL: https://api.churnkey.co/v1/data
  baseurl_source: declared
  description: Cancel Flow session data and aggregations (Data API).
  name: Churnkey Sessions API
  slug: churnkey-sessions-api
artifact_total: 22
collections:
- collection_type: open
  name: Churnkey Billing Contacts API
  slug: open-churnkey-billing-contacts-api
- collection_type: open
  name: Churnkey Billing Contacts Customers API
  slug: open-churnkey-customers-api
- collection_type: open
  name: Churnkey Billing Contacts Data Subject Requests API
  slug: open-churnkey-data-subject-requests-api
- collection_type: open
  name: Churnkey Billing Contacts Events API
  slug: open-churnkey-events-api
- collection_type: open
  name: Churnkey Billing Contacts Sessions API
  slug: open-churnkey-sessions-api
- collection_type: open
  name: Churnkey API
  slug: open-churnkey
common:
- group: company
  title: ''
  type: Blog
  url: https://churnkey.co/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://churnkey.co/blog/rss/
- group: other
  href: https://artifacts.apis.io/churnkey/capabilities/churnkey-capability-edges.yml
  title: Churnkey Business Capability Map
  type: CapabilityMap
  url: capabilities/churnkey-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/churnkey/agentic-access/churnkey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/churnkey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/churnkey/security/churnkey-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/churnkey-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/churnkey/security/churnkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/churnkey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/churnkey/authentication/churnkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/churnkey-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/churnkey
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/churnkey
- group: company
  title: ''
  type: Website
  url: https://churnkey.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.churnkey.co
- group: commercial
  href: https://artifacts.apis.io/churnkey/plans/churnkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/churnkey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/churnkey/rate-limits/churnkey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/churnkey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/churnkey/finops/churnkey-finops.yml
  title: ''
  type: FinOps
  url: finops/churnkey-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://churnkey.co/pricing
- group: other
  href: https://artifacts.apis.io/churnkey/compliance/churnkey-compliance.yml
  title: ''
  type: Attestations
  url: compliance/churnkey-compliance.yml
created: '2026-07-10'
description: Churnkey is retention and growth infrastructure for subscription companies. It provides personalized Cancel Flows that intercept subscription cancellations with pauses, discounts, plan changes and surveys; Failed Payment Recovery (dunning) that recovers involuntary churn; and Reactivation campaigns that win back churned customers. Churnkey embeds via a JavaScript SDK authenticated with a server-computed HMAC authHash, and exposes REST APIs for session/analytics data, event tracking, customer updates, billing-contact management, and GDPR data-subject requests, plus signed webhooks. It integrates with Stripe, Chargebee, Paddle, Braintree, and Maxio.
finops:
- has_sources: true
  method: generated
  name: Churnkey Finops
  primary_unit: ''
  service_category: Retention and Subscription Management
  slug: churnkey-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/churnkey.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.churnkey.co over HTTP.
  name: Churnkey MCP Server
  slug: churnkey
modified: '2026-10-06'
name: Churnkey
nav: Providers
network: true
overview: 'Churnkey publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Billing Contacts API, Customers API, Data Subject Requests API, and 4 more. Tagged areas include Churn Prevention, Retention, Cancellation Flows, Failed Payment Recovery, and Dunning.


  The Churnkey catalog on APIs.io includes 1 Spectral governance ruleset.


  Churnkey''s developer surface includes engineering blog, authentication, documentation, pricing, and 12 more developer resources.'
plans:
- name: Churnkey Plans Pricing
  plan_count: 4
  slug: churnkey-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Churnkey Rate Limits
  slug: churnkey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Churnkey API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: churnkey-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 43.7
    developer_ergonomics: 24.4
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/churnkey/churnkey-2026-07-25T205328.png
security:
- kind: authentication
  name: Churnkey Authentication
  slug: churnkey-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Churnkey Domain Security
  slug: churnkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Churnkey Trust Center
  slug: churnkey-trust-center
  summary_line: SOC 2, GDPR
slug: churnkey
tags:
- Churn Prevention
- Retention
- Cancellation Flows
- Failed Payment Recovery
- Dunning
- Reactivation
- Subscription
- Software-as-a-Service
website: https://churnkey.co
---
