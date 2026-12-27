---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://vndly.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.workday.com/en-us/products/vndly-vms/overview.html — a different registrable domain (vndly.com -> workday.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 0
artifact_total: 1
common:
- group: other
  title: Workday
  type: ParentCompany
  url: https://apis.io/providers/workday/
- group: auth
  href: https://artifacts.apis.io/vndly/security/vndly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vndly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vndly.com/
- group: other
  title: ''
  type: Product
  url: https://www.workday.com/en-us/products/vndly-vms/overview.html
created: '2026-07-17'
description: VNDLY is a cloud-based vendor management system (VMS) for managing contingent workforce, external labor, statements of work (SOW), and services procurement. Founded in 2017 and headquartered in Mason, Ohio, VNDLY was acquired by Workday in 2021 and is now offered as Workday VNDLY, pairing with Workday Human Capital Management (HCM) for total workforce optimization. The company no longer operates an independent public developer portal or API surface; integration is delivered through the Workday platform. This profile originated as a portfolio-company lead (Battery Ventures, Insight Partners) surfaced into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vndly.png
layout: provider
modified: '2026-07-21'
name: VNDLY
nav: Providers
network: true
overview: VNDLY is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vendor Management, VMs, Contingent Workforce, and HCM.
random_paper: 37
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 18.8
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.5
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vndly/vndly-2026-09-02T170157.png
security:
- kind: domain-security
  name: VNDLY Domain Security
  slug: vndly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vndly
tags:
- Company
- Vendor Management
- VMs
- Contingent Workforce
- HCM
- Procurement
- Workday
website: https://vndly.com/
---
