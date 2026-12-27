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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Baremetrics Agentic Access
  operation_count: 14
  slug: baremetrics-agentic-access
  summary_line: 14 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.baremetrics.com/v1
  baseurl_source: declared
  description: The Annotations API from Baremetrics — 2 operation(s) for annotations.
  name: Baremetrics Annotations API
  slug: baremetrics-annotations-api
- baseURL: https://api.baremetrics.com/v1
  baseurl_source: declared
  description: The Charges API from Baremetrics — 2 operation(s) for charges.
  name: Baremetrics Charges API
  slug: baremetrics-charges-api
- baseURL: https://api.baremetrics.com/v1
  baseurl_source: declared
  description: The Customers API from Baremetrics — 2 operation(s) for customers.
  name: Baremetrics Customers API
  slug: baremetrics-customers-api
- baseURL: https://api.baremetrics.com/v1
  baseurl_source: declared
  description: The Events API from Baremetrics — 1 operation(s) for events.
  name: Baremetrics Events API
  slug: baremetrics-events-api
- baseURL: https://api.baremetrics.com/v1
  baseurl_source: declared
  description: The Metrics API from Baremetrics — 1 operation(s) for metrics.
  name: Baremetrics Metrics API
  slug: baremetrics-metrics-api
- baseURL: https://api.baremetrics.com/v1
  baseurl_source: declared
  description: The Plans API from Baremetrics — 2 operation(s) for plans.
  name: Baremetrics Plans API
  slug: baremetrics-plans-api
- baseURL: https://api.baremetrics.com/v1
  baseurl_source: declared
  description: The Subscriptions API from Baremetrics — 2 operation(s) for subscriptions.
  name: Baremetrics Subscriptions API
  slug: baremetrics-subscriptions-api
artifact_total: 22
collections:
- collection_type: open
  name: Baremetrics Annotations API
  slug: open-baremetrics-annotations-api
- collection_type: open
  name: Baremetrics Annotations Charges API
  slug: open-baremetrics-charges-api
- collection_type: open
  name: Baremetrics Annotations Customers API
  slug: open-baremetrics-customers-api
- collection_type: open
  name: Baremetrics Annotations Events API
  slug: open-baremetrics-events-api
- collection_type: open
  name: Baremetrics Annotations Metrics API
  slug: open-baremetrics-metrics-api
- collection_type: open
  name: Baremetrics Annotations Plans API
  slug: open-baremetrics-plans-api
- collection_type: open
  name: Baremetrics Annotations Subscriptions API
  slug: open-baremetrics-subscriptions-api
common:
- group: other
  href: https://artifacts.apis.io/baremetrics/capabilities/baremetrics-capability-edges.yml
  title: Baremetrics Business Capability Map
  type: CapabilityMap
  url: capabilities/baremetrics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/baremetrics/agentic-access/baremetrics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/baremetrics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/baremetrics/security/baremetrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baremetrics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/baremetrics/authentication/baremetrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/baremetrics-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://baremetrics.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.baremetrics.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/baremetrics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/baremetrics
- group: company
  title: ''
  type: Blog
  url: https://baremetrics.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://baremetrics.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.baremetrics.com
- group: other
  title: ''
  type: X
  url: https://x.com/baremetrics
- group: commercial
  href: https://artifacts.apis.io/baremetrics/plans/baremetrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/baremetrics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/baremetrics/rate-limits/baremetrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/baremetrics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/baremetrics/finops/baremetrics-finops.yml
  title: ''
  type: FinOps
  url: finops/baremetrics-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://baremetrics.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: Baremetrics is a subscription analytics platform providing a REST API for accessing MRR, ARR, churn rate, LTV, customer metrics, and revenue forecasting data from Stripe and other billing sources. It helps subscription businesses track, analyze, and improve financial performance with real-time dashboards and automated reporting.
finops:
- has_sources: false
  method: generated
  name: Baremetrics Finops
  primary_unit: ''
  service_category: ''
  slug: baremetrics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/baremetrics.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.baremetrics.com over HTTP.
  name: Baremetrics MCP Server
  slug: baremetrics
modified: '2026-06-13'
name: Baremetrics
nav: Providers
network: true
overview: 'Baremetrics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Annotations API, Charges API, Customers API, and 4 more. Tagged areas include Subscription Analytics, MRR, ARR, Churn Rate, and LTV.


  The Baremetrics catalog on APIs.io includes 1 Spectral governance ruleset.


  Baremetrics'' developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Baremetrics Plans Pricing
  plan_count: 3
  slug: baremetrics-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Baremetrics Rate Limits
  slug: baremetrics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Baremetrics API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: baremetrics-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/baremetrics/baremetrics-2026-06-20T173000.png
security:
- kind: authentication
  name: Baremetrics Authentication
  slug: baremetrics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Baremetrics Domain Security
  slug: baremetrics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: baremetrics
tags:
- Subscription Analytics
- MRR
- ARR
- Churn Rate
- LTV
- Revenue
- Stripe
- Financial Metrics
- Software-as-a-Service
website: https://baremetrics.com
---
