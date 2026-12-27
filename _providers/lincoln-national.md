---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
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
    agent_skills: false
    agentic_access: derived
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
  score: 15.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lincoln National Agentic Access
  operation_count: 3
  slug: lincoln-national-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.lincolnfinancial.com
  baseurl_source: spec
  description: The Enrollment API from Lincoln National — 1 operation(s) for enrollment.
  name: Lincoln National Enrollment API
  slug: lincoln-national-enrollment-api
- baseURL: https://www.lincolnfinancial.com
  baseurl_source: spec
  description: The Eoi API from Lincoln National — 1 operation(s) for eoi.
  name: Lincoln National Eoi API
  slug: lincoln-national-eoi-api
- baseURL: https://www.lincolnfinancial.com
  baseurl_source: spec
  description: The Plan Design API from Lincoln National — 1 operation(s) for plan design.
  name: Lincoln National Plan Design API
  slug: lincoln-national-plan-design-api
artifact_total: 13
collections:
- collection_type: open
  name: Lincoln Financial LincSmart APIs Enrollment API
  slug: open-lincoln-national-enrollment-api
- collection_type: open
  name: Lincoln Financial LincSmart APIs Enrollment Eoi API
  slug: open-lincoln-national-eoi-api
- collection_type: open
  name: Lincoln Financial LincSmart APIs Enrollment Plan Design API
  slug: open-lincoln-national-plan-design-api
- collection_type: open
  name: Lincoln Financial LincSmart APIs
  slug: open-lincoln-national
common:
- group: commercial
  href: https://artifacts.apis.io/lincoln-national/plans/lincoln-national-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lincoln-national-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lincoln-national/rate-limits/lincoln-national-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lincoln-national-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lincoln-national/finops/lincoln-national-finops.yml
  title: ''
  type: FinOps
  url: finops/lincoln-national-finops.yml
- group: other
  href: https://artifacts.apis.io/lincoln-national/capabilities/lincoln-national-capability-edges.yml
  title: Lincoln National Business Capability Map
  type: CapabilityMap
  url: capabilities/lincoln-national-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lincoln-national/agentic-access/lincoln-national-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lincoln-national-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lincoln-national/security/lincoln-national-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lincoln-national-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lincolnfinancial
- group: company
  title: ''
  type: Website
  url: https://www.lincolnfinancial.com
- group: other
  title: ''
  type: LincSmartPlatform
  url: https://www.lincolnfinancial.com/public/static/digitalbrochure/gp/lincsmart/index.html
- group: start
  title: ''
  type: Portal
  url: https://www.mylincolnportal.com
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/lincoln-national/refs/heads/main/openapi/lincoln-national-openapi.yml
created: '2026-03-21'
description: Lincoln National Corporation, operating as Lincoln Financial Group, is a diversified financial services company offering annuities, retirement plan services, life insurance, and group protection products. The company provides solutions for employers, brokers, and retirement professionals through its LincSmart platform of API integrations.
finops:
- has_sources: true
  method: generated
  name: Lincoln National Finops
  primary_unit: ''
  service_category: Insurance / Retirement / API
  slug: lincoln-national-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lincoln-national.png
layout: provider
modified: '2026-05-19'
name: Lincoln National
nav: Providers
network: true
overview: 'Lincoln National publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Enrollment API, Eoi API, and Plan Design API. Tagged areas include Annuities, Benefits, Enrollment, Human Resources, and Insurance.


  The Lincoln National catalog on APIs.io includes 1 Spectral governance ruleset.


  Lincoln National''s developer surface includes developer portal and 10 more developer resources.'
plans:
- name: Lincoln National Plans Pricing
  plan_count: 1
  slug: lincoln-national-plans-pricing
press:
- date: ''
  title: Lincoln Financial appoints Neel Adhya as chief AI and data ...
  url: https://www.investing.com/news/company-news/lincoln-financial-appoints-neel-adhya-as-chief-ai-and-data-officer-93CH-4392038
- date: ''
  title: Core earnings rise as Lincoln Financial (NYSE - LNC
  url: https://www.stocktitan.net/sec-filings/LNC/8-k-lincoln-national-corp-reports-material-event-87aa44acf693.html
- date: ''
  title: Lincoln Financial Group expands partnership to support ...
  url: https://www.lincolnfinancial.com/public/aboutus/newsroom/pressreleases/EvolutionIQ
- date: ''
  title: Lincoln Financial Appoints Nilanjan (Neel) Adhya as EVP ...
  url: https://www.businesswire.com/news/home/20251204014069/en/Lincoln-Financial-Appoints-Nilanjan-Neel-Adhya-as-EVP-Chief-AI-Data-and-Analytics-Officer
- date: ''
  title: Delaware Market Conduct Examination Report The Lincoln ...
  url: https://insurance.delaware.gov/wp-content/uploads/sites/15/2025/09/LincolnNationalLifeInsuranceCo2024web.pdf
random_paper: 10
rate_limits:
- limit_count: 1
  name: Lincoln National Rate Limits
  slug: lincoln-national-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Lincoln National API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: lincoln-national-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 23.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lincoln-national/lincoln-national-2026-06-20T184534.png
security:
- kind: domain-security
  name: Lincoln National Domain Security
  slug: lincoln-national-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lincoln-national
tags:
- Annuities
- Benefits
- Enrollment
- Human Resources
- Insurance
- Retirement
- Fortune 500
- Employee Benefits
website: https://www.lincolnfinancial.com
---
