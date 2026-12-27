---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: REST API for managing procurement operations including requisitions, purchase orders, and supplier information.
  name: Oracle Procurement REST API
  slug: oracle-procurement-rest-api
- description: Create, update, and manage purchase orders.
  name: Purchase Orders API
  slug: purchase-orders-api
- description: Manage purchase requisitions and approval workflows.
  name: Requisitions API
  slug: requisitions-api
- description: Access and manage supplier information, sites, and contacts.
  name: Suppliers API
  slug: suppliers-api
- description: Manage blanket purchase agreements and contract terms.
  name: Purchase Agreements API
  slug: purchase-agreements-api
- description: Record and manage receipt transactions for purchased goods and services.
  name: Receipts API
  slug: receipts-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/oracle-procurement/plans/oracle-procurement-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-procurement-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-procurement/rate-limits/oracle-procurement-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-procurement-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-procurement/finops/oracle-procurement-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-procurement-finops.yml
- group: company
  title: ''
  type: Website
  url: https://oracle.com
- group: auth
  href: https://artifacts.apis.io/oracle-procurement/security/oracle-procurement-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-procurement-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/cloud/saas/procurement/23d/fapra/QuickStart.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.oracle.com/en/cloud/get-started/subscriptions-cloud/
- group: start
  title: ''
  type: Portal
  url: https://cloud.oracle.com/
- group: operate
  title: ''
  type: Support
  url: https://www.oracle.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
created: '2024-01-01'
description: A collection of APIs for Oracle Procurement Cloud services, enabling procurement processes, supplier management, purchasing, and spend analysis.
finops:
- has_sources: false
  method: generated
  name: Oracle Procurement Finops
  primary_unit: request
  service_category: API
  slug: oracle-procurement-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-procurement.png
layout: provider
modified: '2026-09-16'
name: Oracle Procurement
nav: Providers
network: true
overview: 'Oracle Procurement is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 5 more. Tagged areas include ERP, Procurement, Purchasing, Spend Management, and Suppliers.


  Oracle Procurement''s developer surface includes getting-started guide, authentication, developer portal, support, and 7 more developer resources.'
plans:
- name: Oracle Procurement Plans Pricing
  plan_count: 3
  slug: oracle-procurement-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Oracle Procurement Rate Limits
  slug: oracle-procurement-rate-limits
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 25.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.83
  coverage:
    artifact_dirs: 6
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 46.5
    discoverability: 44.6
    operational_transparency: 26.2
  previous_composite: 24.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oracle-procurement/oracle-procurement-2026-06-20T191144.png
security:
- kind: domain-security
  name: Oracle Procurement Domain Security
  slug: oracle-procurement-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oracle-procurement
tags:
- ERP
- Procurement
- Purchasing
- Spend Management
- Suppliers
website: https://oracle.com
---
