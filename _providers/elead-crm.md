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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Elead Agentic Access
  operation_count: 14
  slug: elead-crm-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.fortellis.io/sales/v1/elead
  baseurl_source: declared
  description: Sales activities, appointments, and activity history. Endpoints modeled.
  name: Elead Activities API
  slug: elead-crm-activities-api
- baseURL: https://api.fortellis.io/sales/v1/elead
  baseurl_source: declared
  description: Prospect and customer records and their owned vehicles.
  name: Elead Customers API
  slug: elead-crm-customers-api
- baseURL: https://api.fortellis.io/sales/v1/elead
  baseurl_source: declared
  description: Sales opportunities (leads), vehicles of interest, trade-ins, sales team, emails.
  name: Elead Opportunities API
  slug: elead-crm-opportunities-api
- baseURL: https://api.fortellis.io/sales/v1/elead
  baseurl_source: declared
  description: Lookup data supporting the other Vehicle Sales APIs.
  name: Elead Reference Data API
  slug: elead-crm-reference-data-api
artifact_total: 15
collections:
- collection_type: open
  name: Elead Vehicle Sales APIs Activities API
  slug: open-elead-crm-activities-api
- collection_type: open
  name: Elead Vehicle Sales APIs Activities Customers API
  slug: open-elead-crm-customers-api
- collection_type: open
  name: Elead Vehicle Sales APIs Activities Opportunities API
  slug: open-elead-crm-opportunities-api
- collection_type: open
  name: Elead Vehicle Sales APIs Activities Reference Data API
  slug: open-elead-crm-reference-data-api
common:
- group: other
  href: https://artifacts.apis.io/elead-crm/capabilities/elead-crm-capability-edges.yml
  title: Elead Business Capability Map
  type: CapabilityMap
  url: capabilities/elead-crm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/elead-crm/agentic-access/elead-crm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elead-crm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/elead-crm/security/elead-crm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elead-crm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/elead-crm/authentication/elead-crm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elead-crm-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.eleadcrm.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cdk-global
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.fortellis.io/
- group: commercial
  href: https://artifacts.apis.io/elead-crm/plans/elead-crm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elead-crm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elead-crm/rate-limits/elead-crm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elead-crm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/elead-crm/finops/elead-crm-finops.yml
  title: ''
  type: FinOps
  url: finops/elead-crm-finops.yml
created: '2026-07-10'
description: Elead (eLEAD / Elead CRM) is an automotive dealership CRM for sales, BDC, and service, now part of CDK Global. Elead exposes a set of partner-gated Vehicle Sales REST APIs - Sales Opportunities, Sales Customers, Sales Activities, and Product Reference Data - published through the CDK Fortellis Automotive Commerce Exchange. The APIs let certified software providers and dealers search and manage prospects/customers, sales opportunities (leads), vehicles of interest and trade-ins, sales teams, and activities inside Elead CRM. Access is not open self-service - developers must be Fortellis users, create a Fortellis solution to obtain client credentials, and have the dealer activate the subscription. There is no public WebSocket API.
finops:
- has_sources: true
  method: generated
  name: Elead Finops
  primary_unit: ''
  service_category: CRM and Sales
  slug: elead-crm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elead-crm.png
layout: provider
modified: '2026-07-10'
name: Elead
nav: Providers
network: true
overview: 'Elead publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Activities API, Customers API, Opportunities API, and 1 more. Tagged areas include CRM, Automotive, Dealership, Sales, and Leads.


  The Elead catalog on APIs.io includes 1 Spectral governance ruleset.


  Elead''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Elead Plans Pricing
  plan_count: 2
  slug: elead-crm-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Elead Rate Limits
  slug: elead-crm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Elead API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: elead-crm-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 26.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.83
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 49.5
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/elead-crm/elead-crm-2026-07-25T213057.png
security:
- kind: authentication
  name: Elead Authentication
  slug: elead-crm-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Elead Domain Security
  slug: elead-crm-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: elead-crm
tags:
- CRM
- Automotive
- Dealership
- Sales
- Leads
- Fortellis
- CDK Global
website: https://www.eleadcrm.com
---
