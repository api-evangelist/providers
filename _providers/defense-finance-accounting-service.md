---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
collections:
- collection_type: open
  name: API Collection
  slug: open-defense-finance-accounting-service
common:
- group: commercial
  href: https://artifacts.apis.io/defense-finance-accounting-service/plans/defense-finance-accounting-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defense-finance-accounting-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defense-finance-accounting-service/rate-limits/defense-finance-accounting-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defense-finance-accounting-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defense-finance-accounting-service/finops/defense-finance-accounting-service-finops.yml
  title: ''
  type: FinOps
  url: finops/defense-finance-accounting-service-finops.yml
- group: auth
  href: https://artifacts.apis.io/defense-finance-accounting-service/security/defense-finance-accounting-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-finance-accounting-service-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/defense-finance-accounting-service/llms/defense-finance-accounting-service-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defense-finance-accounting-service-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dfas
- group: company
  title: ''
  type: Website
  url: https://www.dfas.mil
- group: company
  title: ''
  type: About
  url: https://www.dfas.mil/About-DFAS/
- group: other
  title: ''
  type: myPay
  url: https://mypay.dfas.mil
- group: operate
  title: ''
  type: Contact
  url: https://www.dfas.mil/Customer-Service/
created: '2024-12-03'
description: The Defense Finance and Accounting Service (DFAS) is the agency within the Department of Defense responsible for paying members of the U.S. military, DoD civilian employees, contractors, and annuitants, as well as providing finance and accounting services to DoD components and other federal agencies. DFAS exposes member-facing self-service portals such as myPay but does not currently publish a public developer API.
finops:
- has_sources: false
  method: generated
  name: Defense Finance and Accounting Service Finops
  primary_unit: ''
  service_category: API
  slug: defense-finance-accounting-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defense-finance-accounting-service.png
layout: provider
modified: '2026-09-07'
name: Defense Finance and Accounting Service
nav: Providers
network: true
overview: Defense Finance and Accounting Service is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Defense, Department of Defense, Finance, and Accounting.
plans:
- name: Defense Finance and Accounting Service Plans Pricing
  plan_count: 0
  slug: defense-finance-accounting-service-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Defense Finance and Accounting Service Rate Limits
  slug: defense-finance-accounting-service-rate-limits
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.32
  coverage:
    artifact_dirs: 9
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defense-finance-accounting-service/defense-finance-accounting-service-2026-06-20T175832.png
security:
- kind: domain-security
  name: Defense Finance and Accounting Service Domain Security
  slug: defense-finance-accounting-service-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: defense-finance-accounting-service
tags:
- Federal Government
- Defense
- Department of Defense
- Finance
- Accounting
- Military Pay
- Civilian Pay
- Retirement
- Annuitants
website: https://www.dfas.mil
---
