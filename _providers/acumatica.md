---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Contract-based REST API for Acumatica ERP providing programmatic access to financial management, order management, inventory, purchasing, project accounting, CRM, and manufacturing modules. Over 200 d
  name: Acumatica REST API
  slug: acumatica-rest-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/acumatica/security/acumatica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acumatica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.acumatica.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.acumatica.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/acumatica
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acumatica
- group: company
  title: ''
  type: Blog
  url: https://www.acumatica.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acumatica.com/acumatica-erp-pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.acumatica.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/Acumatica
- group: commercial
  href: https://artifacts.apis.io/acumatica/plans/acumatica-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acumatica-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acumatica/rate-limits/acumatica-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acumatica-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acumatica/finops/acumatica-finops.yml
  title: ''
  type: FinOps
  url: finops/acumatica-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/acumatica/Acumatica-AI-Resources
created: '2026-06-13'
description: Acumatica is a cloud ERP platform with a contract-based REST API for managing financial data, inventory, projects, manufacturing, distribution, and business management workflows. The API exposes over 200 default endpoints covering financial management, order management, inventory, purchasing, project accounting, and CRM modules. Endpoints are versioned by release (e.g., 24.200.001 for 2024 R2) and authenticate via OAuth 2.0 or cookie-based sessions.
finops:
- has_sources: false
  method: generated
  name: Acumatica Finops
  primary_unit: ''
  service_category: ''
  slug: acumatica-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acumatica.png
layout: provider
modified: '2026-06-13'
name: Acumatica
nav: Providers
network: true
overview: 'Acumatica is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include ERP, Cloud ERP, Financial Management, Inventory, and Manufacturing.


  Acumatica''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Acumatica Plans Pricing
  plan_count: 4
  slug: acumatica-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Acumatica Rate Limits
  slug: acumatica-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 21.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 17.9
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acumatica/acumatica-2026-06-20T164429.png
security:
- kind: domain-security
  name: Acumatica Domain Security
  slug: acumatica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acumatica
tags:
- ERP
- Cloud ERP
- Financial Management
- Inventory
- Manufacturing
- Distribution
- Project Accounting
- CRM
- Business Management
website: https://www.acumatica.com/
---
