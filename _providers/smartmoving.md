---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SmartMoving Agentic Access
  operation_count: 24
  slug: smartmoving-agentic-access
  summary_line: 24 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Customer (contact / account) records.
  name: SmartMoving Customers API
  slug: smartmoving-customers-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Jobs (booked moves) attached to opportunities.
  name: SmartMoving Jobs API
  slug: smartmoving-jobs-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Inbound lead intake from websites and third-party providers.
  name: SmartMoving Lead Provider API
  slug: smartmoving-lead-provider-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Sales pipeline leads and their statuses.
  name: SmartMoving Leads API
  slug: smartmoving-leads-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Sales opportunities - quotes and estimates.
  name: SmartMoving Opportunities API
  slug: smartmoving-opportunities-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Account lookup data - branches, users, service types, referral sources.
  name: SmartMoving Reference Data API
  slug: smartmoving-reference-data-api
artifact_total: 20
collections:
- collection_type: open
  name: SmartMoving Open Customers API
  slug: open-smartmoving-customers-api
- collection_type: open
  name: SmartMoving Open Customers Jobs API
  slug: open-smartmoving-jobs-api
- collection_type: open
  name: SmartMoving Open Customers Lead Provider API
  slug: open-smartmoving-lead-provider-api
- collection_type: open
  name: SmartMoving Open Customers Leads API
  slug: open-smartmoving-leads-api
- collection_type: open
  name: SmartMoving Open Customers Opportunities API
  slug: open-smartmoving-opportunities-api
- collection_type: open
  name: SmartMoving Open Customers Reference Data API
  slug: open-smartmoving-reference-data-api
- collection_type: open
  name: SmartMoving Open API
  slug: open-smartmoving
common:
- group: other
  href: https://artifacts.apis.io/smartmoving/capabilities/smartmoving-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/smartmoving-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smartmoving/agentic-access/smartmoving-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartmoving-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartmoving/security/smartmoving-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartmoving-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smartmoving/authentication/smartmoving-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartmoving-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartmoving.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartmoving-software
- group: docs
  title: ''
  type: Documentation
  url: https://help.smartmoving.com/en/articles/9739804-smartmoving-s-open-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://smartmoving-prod-api-management.developer.azure-api.net/
- group: commercial
  href: https://artifacts.apis.io/smartmoving/plans/smartmoving-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartmoving-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smartmoving/rate-limits/smartmoving-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartmoving-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartmoving/finops/smartmoving-finops.yml
  title: ''
  type: FinOps
  url: finops/smartmoving-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.smartmoving.com/blog/rss.xml
created: '2026-07-04'
description: SmartMoving is an all-in-one CRM and operations platform for moving companies, covering lead capture, sales and estimating, booking, dispatch and scheduling, storage, and customer follow-up. SmartMoving exposes a documented Open API (Azure API Management) to Growth Plan customers, authenticated with an x-api-key header, that reads and writes the platform's core CRM objects - customers, opportunities (quotes/estimates), leads, jobs/moves, payments, and follow-ups - plus a free, universally available Lead API for pushing new leads into an account from any lead provider or website. The API is offered in two tiers - Basic (read-only, for reporting and analytics) and Premium (read/write plus webhooks, for full integration and automation).
finops:
- has_sources: true
  method: generated
  name: SmartMoving Finops
  primary_unit: ''
  service_category: Business Software - Moving CRM
  slug: smartmoving-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartmoving.png
layout: provider
modified: '2026-07-04'
name: SmartMoving
nav: Providers
network: true
overview: 'SmartMoving publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Customers API, Jobs API, Lead Provider API, and 3 more. Tagged areas include Moving Software, CRM, Field Service Management, Moving Company, and Lead Management.


  The SmartMoving catalog on APIs.io includes 1 Spectral governance ruleset.


  SmartMoving''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: SmartMoving Plans Pricing
  plan_count: 3
  slug: smartmoving-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: SmartMoving Rate Limits
  slug: smartmoving-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: SmartMoving API Rules
  rule_count: 68
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 3
  slug: smartmoving-rules
score:
  band: thin
  composite: 28.1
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
    base: 30.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 45.6
    developer_ergonomics: 41.7
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smartmoving/smartmoving-2026-09-02T155934.png
security:
- kind: authentication
  name: SmartMoving Authentication
  slug: smartmoving-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SmartMoving Domain Security
  slug: smartmoving-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartmoving
tags:
- Moving Software
- CRM
- Field Service Management
- Moving Company
- Lead Management
- Dispatch
website: https://www.smartmoving.com
---
