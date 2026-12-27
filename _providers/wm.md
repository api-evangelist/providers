---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: WM Agentic Access
  operation_count: 27
  slug: wm-agentic-access
  summary_line: 27 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.wm.com/v1
  baseurl_source: declared
  description: Notes, email, and issue activity on an account.
  name: WM Activities API
  slug: wm-activities-api
- baseURL: https://api.wm.com/v1
  baseurl_source: declared
  description: Service cases and pickup tickets.
  name: WM Cases & Tickets API
  slug: wm-cases-tickets-api
- baseURL: https://api.wm.com/v1
  baseurl_source: declared
  description: Billing and service contacts on an account.
  name: WM Contacts API
  slug: wm-contacts-api
- baseURL: https://api.wm.com/v1
  baseurl_source: declared
  description: Invoice history and account balance.
  name: WM Invoices & Balance API
  slug: wm-invoices-balance-api
- baseURL: https://api.wm.com/v1
  baseurl_source: declared
  description: Account profile settings and communication preferences.
  name: WM Profiles & Preferences API
  slug: wm-profiles-preferences-api
- baseURL: https://api.wm.com/v1
  baseurl_source: declared
  description: Routing and hauling material information.
  name: WM Service Operations & Materials API
  slug: wm-service-operations-materials-api
- baseURL: https://api.wm.com/v1
  baseurl_source: declared
  description: Base rates and invoice fees.
  name: WM Service Pricing API
  slug: wm-service-pricing-api
- baseURL: https://api.wm.com/v1
  baseurl_source: declared
  description: Account services, schedule, status, and ETA.
  name: WM Services API
  slug: wm-services-api
artifact_total: 24
collections:
- collection_type: open
  name: WM Customer Activities API
  slug: open-wm-activities-api
- collection_type: open
  name: WM Customer Activities Cases & Tickets API
  slug: open-wm-cases-tickets-api
- collection_type: open
  name: WM Customer Activities Contacts API
  slug: open-wm-contacts-api
- collection_type: open
  name: WM Customer Activities Invoices & Balance API
  slug: open-wm-invoices-balance-api
- collection_type: open
  name: WM Customer Activities Profiles & Preferences API
  slug: open-wm-profiles-preferences-api
- collection_type: open
  name: WM Customer Activities Service Operations & Materials API
  slug: open-wm-service-operations-materials-api
- collection_type: open
  name: WM Customer Activities Service Pricing API
  slug: open-wm-service-pricing-api
- collection_type: open
  name: WM Customer Activities Services API
  slug: open-wm-services-api
- collection_type: open
  name: WM Customer API
  slug: open-wm
common:
- group: other
  href: https://artifacts.apis.io/wm/capabilities/wm-capability-edges.yml
  title: WM Business Capability Map
  type: CapabilityMap
  url: capabilities/wm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wm/agentic-access/wm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wm/security/wm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wm/authentication/wm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wm-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.wm.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.wm.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/waste-management
- group: commercial
  href: https://artifacts.apis.io/wm/plans/wm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wm/rate-limits/wm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wm/finops/wm-finops.yml
  title: ''
  type: FinOps
  url: finops/wm-finops.yml
created: '2026-07-03'
description: WM (formerly Waste Management, Inc.) is North America's largest integrated environmental solutions company, serving nearly 20 million municipal, commercial, industrial, and residential customers through collection, transfer, recycling, landfill, and waste-to-energy operations. WM does not run a self-serve, publicly-signup developer platform. It publishes a documented partner/customer REST API at api.wm.com covering account-level service and billing data - service details and pickup schedules, live service status and truck ETA, routing and hauling material information, pricing, invoices and aging balance, communication preferences, contacts, cases, tickets, and account activity notes. Access requires a WM-issued ClientId plus a JSON Web Token (JWT) and is granted on request to existing commercial/enterprise customers and integration partners by emailing apiaccess@wm.com; there is no open, self-serve API key signup.
finops:
- has_sources: true
  method: generated
  name: WM Finops
  primary_unit: ''
  service_category: Field Services and Waste Management
  slug: wm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wm.png
layout: provider
modified: '2026-07-03'
name: WM
nav: Providers
network: true
overview: 'WM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activities API, Cases & Tickets API, Contacts API, and 5 more. Tagged areas include Waste Management, Recycling, Environmental Services, Field Service Management, and Logistics.


  The WM catalog on APIs.io includes 1 Spectral governance ruleset.


  WM''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: WM Plans Pricing
  plan_count: 1
  slug: wm-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: WM Rate Limits
  slug: wm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: WM API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 3
  slug: wm-rules
score:
  band: thin
  composite: 27.2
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
    base: 28.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.18
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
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
screenshot: https://apis.io/screenshots/wm/wm-2026-09-02T170901.png
security:
- kind: authentication
  name: WM Authentication
  slug: wm-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WM Domain Security
  slug: wm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wm
tags:
- Waste Management
- Recycling
- Environmental Services
- Field Service Management
- Logistics
- Account Management
- Enterprise
- B2B
website: https://www.wm.com
---
