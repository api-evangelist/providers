---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Tradify Agentic Access
  operation_count: 9
  slug: tradify-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: (Modeled) Customers / contacts and their job sites.
  name: Tradify Customers API
  slug: tradify-customers-api
- description: (Modeled) Invoices generated from jobs, quotes, or templates.
  name: Tradify Invoices API
  slug: tradify-invoices-api
- description: (Modeled) Job records with linked customers, sites, and notes.
  name: Tradify Jobs API
  slug: tradify-jobs-api
- description: (Modeled) Quotes / estimates built from templates and pricelists.
  name: Tradify Quotes API
  slug: tradify-quotes-api
- description: (Modeled) Time entries captured against jobs.
  name: Tradify Timesheets API
  slug: tradify-timesheets-api
artifact_total: 18
collections:
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers API
  slug: open-tradify-customers-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers Invoices API
  slug: open-tradify-invoices-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers Jobs API
  slug: open-tradify-jobs-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers Quotes API
  slug: open-tradify-quotes-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers Timesheets API
  slug: open-tradify-timesheets-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API)
  slug: open-tradify
common:
- group: company
  title: ''
  type: Blog
  url: https://www.tradifyhq.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.tradifyhq.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/tradify/capabilities/tradify-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tradify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tradify/agentic-access/tradify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tradify/security/tradify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tradify/authentication/tradify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradify-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tradify-App
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradify
- group: company
  title: ''
  type: Website
  url: https://www.tradifyhq.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.tradifyhq.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/tradify/plans/tradify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tradify/rate-limits/tradify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tradify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tradify/finops/tradify-finops.yml
  title: ''
  type: FinOps
  url: finops/tradify-finops.yml
created: '2026-07-12'
description: Tradify is all-in-one job management software for trade and service businesses (electricians, plumbers, HVAC, builders and other contractors), covering enquiries, quotes, jobs, scheduling and dispatch, timesheets, purchase orders, and invoicing from web and mobile apps. Tradify is an Access company. IMPORTANT ACCESS NOTE - as of this review Tradify does NOT publish an open, self-serve, documented public developer API, developer portal, API keys, or webhooks. Its supported programmatic surface is limited to pre-built accounting and payment partner integrations (Xero, MYOB Business, QuickBooks Online, Sage, and Stripe). A live application backend host (api.tradifyhq.com) exists but is undocumented, session-authenticated, and reserved for Tradify's own web and mobile clients; third parties reach Tradify data only through those partner integrations or through unofficial proxies that automate the authenticated session. The API entries below are MODELED from Tradify's product capabilities
  and are not confirmed against official public API documentation.
finops:
- has_sources: true
  method: generated
  name: Tradify Finops
  primary_unit: ''
  service_category: Business Application Software
  slug: tradify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tradify.png
layout: provider
modified: '2026-10-06'
name: Tradify
nav: Providers
network: true
overview: 'Tradify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Customers API, Invoices API, Jobs API, and 2 more. Tagged areas include Job Management, Trade, Field Service Management, Scheduling, and Quoting.


  The Tradify catalog on APIs.io includes 1 Spectral governance ruleset.


  Tradify''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Tradify Plans Pricing
  plan_count: 5
  slug: tradify-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Tradify Rate Limits
  slug: tradify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Tradify API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: tradify-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 44.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 24.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tradify/tradify-2026-09-02T164105.png
security:
- kind: authentication
  name: Tradify Authentication
  slug: tradify-authentication
  summary_line: session · 2 schemes
- kind: domain-security
  name: Tradify Domain Security
  slug: tradify-domain-security
  summary_line: HSTS · DMARC
slug: tradify
tags:
- Job Management
- Trade
- Field Service Management
- Scheduling
- Quoting
- Invoicing
- Timesheets
- Contractors
- Software-as-a-Service
website: https://www.tradifyhq.com
---
