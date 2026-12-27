---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 1
  name: ReviewFlowz Agentic Access
  operation_count: 122
  slug: reviewflowz-com-agentic-access
  summary_line: 122 operations · 64 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Account API from ReviewFlowz — 5 operation(s) for account.
  name: ReviewFlowz Account API
  slug: reviewflowz-com-account-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Alerts API from ReviewFlowz — 3 operation(s) for alerts.
  name: ReviewFlowz Alerts API
  slug: reviewflowz-com-alerts-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Analytics API from ReviewFlowz — 6 operation(s) for analytics.
  name: ReviewFlowz Analytics API
  slug: reviewflowz-com-analytics-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Dimensions API from ReviewFlowz — 6 operation(s) for dimensions.
  name: ReviewFlowz Dimensions API
  slug: reviewflowz-com-dimensions-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Organize API from ReviewFlowz — 11 operation(s) for organize.
  name: ReviewFlowz Organize API
  slug: reviewflowz-com-organize-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Ratings API from ReviewFlowz — 2 operation(s) for ratings.
  name: ReviewFlowz Ratings API
  slug: reviewflowz-com-ratings-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Replies API from ReviewFlowz — 6 operation(s) for replies.
  name: ReviewFlowz Replies API
  slug: reviewflowz-com-replies-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Review requests API from ReviewFlowz — 17 operation(s) for review requests.
  name: ReviewFlowz Review requests API
  slug: reviewflowz-com-review-requests-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Reviews API from ReviewFlowz — 3 operation(s) for reviews.
  name: ReviewFlowz Reviews API
  slug: reviewflowz-com-reviews-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Sources API from ReviewFlowz — 5 operation(s) for sources.
  name: ReviewFlowz Sources API
  slug: reviewflowz-com-sources-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Tools API from ReviewFlowz — 5 operation(s) for tools.
  name: ReviewFlowz Tools API
  slug: reviewflowz-com-tools-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Webhooks API from ReviewFlowz — 8 operation(s) for webhooks.
  name: ReviewFlowz Webhooks API
  slug: reviewflowz-com-webhooks-api
- baseURL: https://api.reviewflowz.com/v3
  baseurl_source: declared
  description: The Widgets API from ReviewFlowz — 2 operation(s) for widgets.
  name: ReviewFlowz Widgets API
  slug: reviewflowz-com-widgets-api
artifact_total: 29
asyncapis:
- description: ''
  name: Reviewflowz Com Webhooks
  slug: reviewflowz-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/reviewflowz-com/capabilities/reviewflowz-com-capability-edges.yml
  title: ReviewFlowz Business Capability Map
  type: CapabilityMap
  url: capabilities/reviewflowz-com-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reviewflowz.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reviewflowz.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/reviewflowz-com/agentic-access/reviewflowz-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reviewflowz-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/reviewflowz-com/rate-limits/reviewflowz-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reviewflowz-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reviewflowz-com/plans/reviewflowz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reviewflowz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reviewflowz-com/rules/reviewflowz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/reviewflowz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/reviewflowz-com/json-ld/reviewflowz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reviewflowz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/reviewflowz-com/vocabulary/reviewflowz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reviewflowz-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reviewflowz-com/asyncapi/reviewflowz-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reviewflowz-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/reviewflowz-com/data-model/reviewflowz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reviewflowz-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/reviewflowz-com/conventions/reviewflowz-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reviewflowz-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/reviewflowz-com/conventions/reviewflowz-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reviewflowz-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reviewflowz-com/security/reviewflowz-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/reviewflowz-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reviewflowz-com/authentication/reviewflowz-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reviewflowz-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/reviewflowz-com/errors/reviewflowz-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reviewflowz-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reviewflowz-com/conformance/reviewflowz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reviewflowz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reviewflowz-com/llms/reviewflowz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reviewflowz-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/reviewflowz-com/well-known/reviewflowz-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reviewflowz-com-security.txt
- group: auth
  href: https://artifacts.apis.io/reviewflowz-com/well-known/reviewflowz-com-reviewflowz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reviewflowz-com-reviewflowz-security.txt
- group: auth
  href: https://artifacts.apis.io/reviewflowz-com/well-known/reviewflowz-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reviewflowz-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/reviewflowz-com/well-known/reviewflowz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reviewflowz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reviewflowz-com/hosts/reviewflowz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reviewflowz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reviewflowz-com/vendors/reviewflowz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reviewflowz-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/reviewflowz-com/packages/reviewflowz-com-packages.yml
  title: ''
  type: SDKs
  url: packages/reviewflowz-com-packages.yml
- group: build
  href: https://artifacts.apis.io/reviewflowz-com/packages/reviewflowz-com-packages.yml
  title: ''
  type: Packages
  url: packages/reviewflowz-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reviewflowz
- group: auth
  href: https://artifacts.apis.io/reviewflowz-com/scopes/reviewflowz-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/reviewflowz-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/reviewflowz-com/security/reviewflowz-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reviewflowz-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reviewflowz-com/security/reviewflowz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reviewflowz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reviewflowz.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.reviewflowz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.reviewflowz.com/v3/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.reviewflowz.com/v3/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.reviewflowz.com/review-api
- group: operate
  title: ''
  type: Support
  url: https://help.reviewflowz.com
- group: company
  title: ''
  type: Blog
  url: https://www.reviewflowz.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reviewflowz.com/pricing
created: '2026-11-23'
description: ReviewFlowz provides a platform to manage and respond to customer reviews across multiple channels. It aggregates reviews from platforms like Google, Booking.com, and industry-specific sites, offering AI-powered reply suggestions, analytics, and integrations with BI tools. The service includes features such as review attribution, export to Power BI, and a Review API for developers to pull and push review data. Targeted industries include healthcare, automotive, contractors, hospitality, and retail, with a focus on improving reputation management and customer engagement.
image: https://www.reviewflowz.com/og-default.png
json_schemas:
- name: Account
  property_count: 7
  slug: reviewflowz-com-account
- name: Campaign
  property_count: 13
  slug: reviewflowz-com-campaign
- name: Event
  property_count: 6
  slug: reviewflowz-com-event
- name: Forecast
  property_count: 12
  slug: reviewflowz-com-forecast
- name: Review
  property_count: 28
  slug: reviewflowz-com-review
- name: Source
  property_count: 15
  slug: reviewflowz-com-source
jsonld:
- class_count: 36
  name: Reviewflowz Com Context
  property_count: 182
  slug: reviewflowz-com-context
layout: provider
modified: '2026-11-23'
name: ReviewFlowz
nav: Providers
network: true
overview: 'ReviewFlowz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Alerts API, Analytics API, and 10 more. Tagged areas include Review Management, AI Replies, Integration, Software-as-a-Service, and Multi‑Industry.


  The ReviewFlowz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ReviewFlowz''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: ReviewFlowz Plans Pricing
  plan_count: 6
  slug: reviewflowz-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: ReviewFlowz Rate Limits
  slug: reviewflowz-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ReviewFlowz API Rules
  rule_count: 61
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 14
  slug: reviewflowz-com-rules
scopes:
- name: ReviewFlowz Scopes
  scope_count: 15
  slug: reviewflowz-com-scopes
  summary_line: 15 scopes · authorizationCode
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.25
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 62.8
    discoverability: 83.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: ReviewFlowz Authentication
  slug: reviewflowz-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ReviewFlowz Domain Security
  slug: reviewflowz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ReviewFlowz Vulnerability Disclosure
  slug: reviewflowz-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: reviewflowz-com
tags:
- Review Management
- AI Replies
- Integration
- Software-as-a-Service
- Multi‑Industry
website: https://reviewflowz.com/
---
