---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Joblogic Agentic Access
  operation_count: 52
  slug: joblogic-agentic-access
  summary_line: 52 operations · 31 acting
api_count: 1
apis:
- baseURL: https://api.joblogic.com/api/v1
  baseurl_source: declared
  description: Equipment and plant assets located at sites.
  name: Joblogic Assets API
  slug: joblogic-assets-api
- baseURL: https://api.joblogic.com/api/v1
  baseurl_source: declared
  description: Contacts attached to customers, sites, suppliers, and subcontractors.
  name: Joblogic Contacts API
  slug: joblogic-contacts-api
- baseURL: https://api.joblogic.com/api/v1
  baseurl_source: declared
  description: Customer account records.
  name: Joblogic Customers API
  slug: joblogic-customers-api
- baseURL: https://api.joblogic.com/api/v1
  baseurl_source: declared
  description: Field engineers / mobile workforce.
  name: Joblogic Engineers API
  slug: joblogic-engineers-api
- baseURL: https://api.joblogic.com/api/v1
  baseurl_source: declared
  description: Standard, customer-grouped, and PPM invoices.
  name: Joblogic Invoices API
  slug: joblogic-invoices-api
- baseURL: https://api.joblogic.com/api/v1
  baseurl_source: declared
  description: Work orders and their costs.
  name: Joblogic Jobs API
  slug: joblogic-jobs-api
- baseURL: https://api.joblogic.com/api/v1
  baseurl_source: declared
  description: Quotes and estimates.
  name: Joblogic Quotes API
  slug: joblogic-quotes-api
- baseURL: https://api.joblogic.com/api/v1
  baseurl_source: declared
  description: Physical service locations belonging to a customer.
  name: Joblogic Sites API
  slug: joblogic-sites-api
- baseURL: https://api.joblogic.com/api/v1
  baseurl_source: declared
  description: Engineer visits scheduled against jobs.
  name: Joblogic Visits API
  slug: joblogic-visits-api
artifact_total: 26
collections:
- collection_type: open
  name: Joblogic Assets API
  slug: open-joblogic-assets-api
- collection_type: open
  name: Joblogic Assets Contacts API
  slug: open-joblogic-contacts-api
- collection_type: open
  name: Joblogic Assets Customers API
  slug: open-joblogic-customers-api
- collection_type: open
  name: Joblogic Assets Engineers API
  slug: open-joblogic-engineers-api
- collection_type: open
  name: Joblogic Assets Invoices API
  slug: open-joblogic-invoices-api
- collection_type: open
  name: Joblogic Assets Jobs API
  slug: open-joblogic-jobs-api
- collection_type: open
  name: Joblogic Assets Quotes API
  slug: open-joblogic-quotes-api
- collection_type: open
  name: Joblogic Assets Sites API
  slug: open-joblogic-sites-api
- collection_type: open
  name: Joblogic Assets Visits API
  slug: open-joblogic-visits-api
- collection_type: open
  name: Joblogic API
  slug: open-joblogic
common:
- group: company
  title: ''
  type: Blog
  url: https://www.joblogic.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.joblogic.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/joblogic/capabilities/joblogic-capability-edges.yml
  title: Joblogic Business Capability Map
  type: CapabilityMap
  url: capabilities/joblogic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/joblogic/agentic-access/joblogic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/joblogic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/joblogic/security/joblogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joblogic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/joblogic/authentication/joblogic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/joblogic-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/job-logic
- group: company
  title: ''
  type: Website
  url: https://www.joblogic.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.joblogic.com/
- group: commercial
  href: https://artifacts.apis.io/joblogic/plans/joblogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joblogic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/joblogic/rate-limits/joblogic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/joblogic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/joblogic/finops/joblogic-finops.yml
  title: ''
  type: FinOps
  url: finops/joblogic-finops.yml
created: '2026-07-12'
description: Joblogic is a cloud field service management (FSM) platform for trades, service, and maintenance contractors - covering customers, sites, assets, jobs, engineer scheduling, mobile workforce, quotes, invoices, stock, and PPM (planned preventative maintenance) contracts. Joblogic exposes a REST API (base path /api/v1) secured with OAuth2 client-credentials tokens issued by a Joblogic IdentityServer, plus outbound webhooks for change events. API access is customer-provisioned - Joblogic issues a Client ID, Client Secret, and Tenant ID and IP-allowlists callers behind a firewall, with a UAT sandbox for integration development.
finops:
- has_sources: true
  method: generated
  name: Joblogic Finops
  primary_unit: ''
  service_category: Field Service Management Software
  slug: joblogic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/joblogic.png
layout: provider
modified: '2026-10-06'
name: Joblogic
nav: Providers
network: true
overview: 'Joblogic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Assets API, Contacts API, Customers API, and 6 more. Tagged areas include Field Service Management, Job Management, Scheduling, Maintenance, and Workforce.


  The Joblogic catalog on APIs.io includes 1 Spectral governance ruleset.


  Joblogic''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Joblogic Plans Pricing
  plan_count: 3
  slug: joblogic-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Joblogic Rate Limits
  slug: joblogic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Joblogic API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: joblogic-rules
score:
  band: thin
  composite: 28.3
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
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.9
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
screenshot: https://apis.io/screenshots/joblogic/joblogic-2026-07-25T223221.png
security:
- kind: authentication
  name: Joblogic Authentication
  slug: joblogic-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Joblogic Domain Security
  slug: joblogic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joblogic
tags:
- Field Service Management
- Job Management
- Scheduling
- Maintenance
- Workforce
- Mobile Workforce
- Trade
- CRM
- Software-as-a-Service
website: https://www.joblogic.com
---
