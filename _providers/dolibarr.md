---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Dolibarr ERP/CRM platform providing full CRUD operations on business objects including contacts, invoices, products, orders, projects, banking entries, and HR records. Available on an
  name: Dolibarr REST API
  slug: dolibarr-rest-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/dolibarr/security/dolibarr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dolibarr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dolibarr.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.dolibarr.org/developer-documentation.php
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/dolibarr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/association-dolibarr
- group: company
  title: ''
  type: Blog
  url: https://www.dolibarr.org/#lastnews
- group: commercial
  title: ''
  type: Pricing
  url: https://wiki.dolibarr.org/index.php/Cloud_Solutions_for_Dolibarr_ERP_CRM
- group: operate
  title: ''
  type: StatusPage
  url: https://www.dolibarr.org
- group: other
  title: ''
  type: X
  url: https://x.com/dolibarr
- group: commercial
  href: https://artifacts.apis.io/dolibarr/plans/dolibarr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dolibarr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dolibarr/rate-limits/dolibarr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dolibarr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dolibarr/finops/dolibarr-finops.yml
  title: ''
  type: FinOps
  url: finops/dolibarr-finops.yml
- group: design
  href: https://artifacts.apis.io/dolibarr/json-ld/dolibarr.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dolibarr.jsonld
created: 2026-06-13
description: Dolibarr is an open-source ERP and CRM platform for businesses, freelancers, and foundations. It provides a REST API for managing contacts, invoices, products, orders, projects, banking, HR, and business module integrations. The API uses standard HTTP methods and JSON, with token-based authentication via the DOLAPIKEY header.
finops:
- has_sources: false
  method: generated
  name: Dolibarr Finops
  primary_unit: ''
  service_category: ''
  slug: dolibarr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dolibarr.png
jsonld:
- class_count: 0
  name: Dolibarr Context
  property_count: 0
  slug: dolibarr
layout: provider
modified: '2026-06-13'
name: Dolibarr
nav: Providers
network: true
overview: 'Dolibarr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ERP, CRM, Open Source, Invoices, and Contacts.


  The Dolibarr catalog on APIs.io includes 1 JSON-LD context.


  Dolibarr''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Dolibarr Plans Pricing
  plan_count: 3
  slug: dolibarr-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Dolibarr Rate Limits
  slug: dolibarr-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 20.4
      score: 7.4
      weight: 0.15
    base: 16.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 10.5
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dolibarr/dolibarr-2026-06-20T180134.png
security:
- kind: domain-security
  name: Dolibarr Domain Security
  slug: dolibarr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dolibarr
tags:
- ERP
- CRM
- Open Source
- Invoices
- Contacts
- Order
- Product
- Project
- Banking
- Human Resources
- Business
website: https://www.dolibarr.org
---
