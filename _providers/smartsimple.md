---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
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
api_count: 7
apis:
- description: 'Get, list, and update (create) records stored in SmartSimple''s Universal Tracking Application (UTA) at Level 1, Level 2, and Level 3 - the grant applications, reviews, and sub-records at the heart of '
  name: SmartSimple SmartConnect Records API
  slug: smartsimple-smartconnect-records-api
- description: Get, list, and update the people (applicants, reviewers, contacts, and internal staff) in a SmartSimple instance via the /API/1/user/ endpoint, including their standard and custom profile fields and m
  name: SmartSimple SmartConnect Users API
  slug: smartsimple-smartconnect-users-api
- description: Get, list, and update the organizations (companies, grantee institutions, and accounts) in a SmartSimple instance via the /API/1/company/ endpoint, with their standard and custom fields and multiple-a
  name: SmartSimple SmartConnect Organizations API
  slug: smartsimple-smartconnect-organizations-api
- description: Get, list, and update UTA transaction records (payments, disbursements, budget lines, and other transactional line items attached to grants) via the /API/1/transactions/ endpoint, with criteria filter
  name: SmartSimple SmartConnect Transactions API
  slug: smartsimple-smartconnect-transactions-api
- description: Download a single file, list the files on a record or field, and keyword-search across files using the SmartConnect Download File, List Files, and Search Files actions. Files are the supporting docume
  name: SmartSimple SmartConnect Files API
  slug: smartsimple-smartconnect-files-api
- description: Consume SmartSimple report data through OData V2, V3, and V4 services, with public (pub) endpoints for openly exposed data and private (pri) endpoints requiring basic authentication - for example /ODa
  name: SmartSimple OData Reporting API
  slug: smartsimple-odata-reporting-api
- description: 'The legacy SOAP Web Services API, exposed per instance via a WSDL at /WS/services/UtaUpdate?wsdl (for example https://smart.smartsimple.biz/WS/services/UtaUpdate?wsdl). It predates SmartConnect - new '
  name: SmartSimple Web Services (SOAP) API
  slug: smartsimple-web-services-soap-api
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/smartsimple/security/smartsimple-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartsimple-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smartsimple/security/smartsimple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartsimple-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartsimple.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartsimple-software-inc
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.smartsimple.com/wiki/APIs
- group: start
  title: ''
  type: InteractiveDemo
  url: https://api.smartsimple.com/devtools/api.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartsimple.com/pricing
- group: commercial
  href: https://artifacts.apis.io/smartsimple/plans/smartsimple-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartsimple-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smartsimple/rate-limits/smartsimple-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartsimple-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartsimple/finops/smartsimple-finops.yml
  title: ''
  type: FinOps
  url: finops/smartsimple-finops.yml
- group: other
  href: https://artifacts.apis.io/smartsimple/compliance/smartsimple-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smartsimple-compliance.yml
created: '2026-07-05'
description: SmartSimple Software builds SmartSimple Cloud, a configurable cloud platform for grants management, research and government funding administration, corporate social responsibility (CSR), scholarships, and case management. The platform exposes three documented programmatic interfaces on each client instance - SmartConnect (a JSON-based RESTful API), an OData reporting API, and a legacy SOAP Web Services API - covering records (UTA Level 1/2/3), users, organizations, transactions, custom fields, and files. Access is instance-scoped - every customer runs on their own alias.smartsimple.com tenant and provisions an API user account or access token, so the documented endpoints are modeled against a customer instance rather than a single public gateway.
finops:
- has_sources: true
  method: generated
  name: SmartSimple Finops
  primary_unit: ''
  service_category: Grants and Funding Management
  slug: smartsimple-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartsimple.png
layout: provider
modified: '2026-07-05'
name: SmartSimple
nav: Providers
network: true
overview: 'SmartSimple is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Grants Management, Research Administration, CSR, Funding, and Case Management.


  SmartSimple''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: SmartSimple Plans Pricing
  plan_count: 3
  slug: smartsimple-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: SmartSimple Rate Limits
  slug: smartsimple-rate-limits
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 16.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smartsimple/smartsimple-2026-09-02T155938.png
security:
- kind: domain-security
  name: SmartSimple Domain Security
  slug: smartsimple-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SmartSimple Trust Center
  slug: smartsimple-trust-center
  summary_line: ISO 27001, HIPAA
slug: smartsimple
tags:
- Grants Management
- Research Administration
- CSR
- Funding
- Case Management
- Software-as-a-Service
- REST
- OData
- SOAP
website: https://www.smartsimple.com
---
