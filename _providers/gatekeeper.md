---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tenant-scoped REST API for the Gatekeeper contract and vendor management platform. Exposes vendors, contracts, employees, custom data, files, events, and workflows. The base URL and interactive docume
  name: Gatekeeper REST API
  slug: rest-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/gatekeeper/security/gatekeeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatekeeper-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gatekeeper-vclm
- group: company
  title: ''
  type: Website
  url: https://www.gatekeeperhq.com
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge.gatekeeperhq.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gatekeeperhq.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.gatekeeperhq.com/demo
- group: operate
  title: ''
  type: Support
  url: https://knowledge.gatekeeperhq.com
- group: learn
  title: ''
  type: Academy
  url: https://academy.gatekeeperhq.com
- group: company
  title: ''
  type: Blog
  url: https://www.gatekeeperhq.com/blog/rss.xml
created: '2026-05-11'
description: Gatekeeper is a SaaS contract lifecycle management (CLM) and vendor management platform that helps procurement, legal, and finance teams capture, approve, store, and renew supplier contracts with workflow automation, e-signature, spend analytics, and risk monitoring. The Gatekeeper REST API exposes vendors, contracts, employees, custom data records, files, workflows, and events so customers can integrate Gatekeeper with ERP, HRIS, and finance systems. API access is per-tenant and authenticated with a tenant-specific API key.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gatekeeper.png
layout: provider
modified: '2026-05-11'
name: Gatekeeper
nav: Providers
network: true
overview: 'Gatekeeper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Contract Management, Contract Lifecycle Management, Vendor Management, Procurement, and Supplier Management.


  Gatekeeper''s developer surface includes documentation, pricing, signup flow, support, academy / training, engineering blog, and 3 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gatekeeper/gatekeeper-2026-06-20T181653.png
security:
- kind: domain-security
  name: Gatekeeper Domain Security
  slug: gatekeeper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gatekeeper
tags:
- Contract Management
- Contract Lifecycle Management
- Vendor Management
- Procurement
- Supplier Management
- Legal Tech
- Risk Management
- E-Signature
website: https://www.gatekeeperhq.com
---
