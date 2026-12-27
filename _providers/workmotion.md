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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: WorkMotion Agentic Access
  operation_count: 20
  slug: workmotion-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.workmotion.com/v1
  baseurl_source: declared
  description: Time-off and leave management.
  name: WorkMotion Absences API
  slug: workmotion-absences-api
- baseURL: https://api.workmotion.com/v1
  baseurl_source: declared
  description: Employment contracts and contract changes.
  name: WorkMotion Contracts API
  slug: workmotion-contracts-api
- baseURL: https://api.workmotion.com/v1
  baseurl_source: declared
  description: Employment cost estimation by country.
  name: WorkMotion Cost Calculator API
  slug: workmotion-cost-calculator-api
- baseURL: https://api.workmotion.com/v1
  baseurl_source: declared
  description: Employment documents attached to a talent.
  name: WorkMotion Documents API
  slug: workmotion-documents-api
- baseURL: https://api.workmotion.com/v1
  baseurl_source: declared
  description: Talents employed through WorkMotion.
  name: WorkMotion Employees API
  slug: workmotion-employees-api
- baseURL: https://api.workmotion.com/v1
  baseurl_source: declared
  description: Accelerated global onboarding workflows.
  name: WorkMotion Onboarding API
  slug: workmotion-onboarding-api
- baseURL: https://api.workmotion.com/v1
  baseurl_source: declared
  description: Event subscription management.
  name: WorkMotion Webhooks API
  slug: workmotion-webhooks-api
artifact_total: 22
collections:
- collection_type: open
  name: WorkMotion Partner Absences API
  slug: open-workmotion-absences-api
- collection_type: open
  name: WorkMotion Partner Absences Contracts API
  slug: open-workmotion-contracts-api
- collection_type: open
  name: WorkMotion Partner Absences Cost Calculator API
  slug: open-workmotion-cost-calculator-api
- collection_type: open
  name: WorkMotion Partner Absences Documents API
  slug: open-workmotion-documents-api
- collection_type: open
  name: WorkMotion Partner Absences Employees API
  slug: open-workmotion-employees-api
- collection_type: open
  name: WorkMotion Partner Absences Onboarding API
  slug: open-workmotion-onboarding-api
- collection_type: open
  name: WorkMotion Partner Absences Webhooks API
  slug: open-workmotion-webhooks-api
- collection_type: open
  name: WorkMotion Partner API
  slug: open-workmotion
common:
- group: other
  href: https://artifacts.apis.io/workmotion/capabilities/workmotion-capability-edges.yml
  title: WorkMotion Business Capability Map
  type: CapabilityMap
  url: capabilities/workmotion-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workmotion/agentic-access/workmotion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workmotion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workmotion/security/workmotion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workmotion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workmotion/authentication/workmotion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workmotion-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.workmotion.com/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workmotion
- group: company
  title: ''
  type: Website
  url: https://www.workmotion.com
- group: docs
  title: ''
  type: Documentation
  url: https://workmotion.com/integrations/
- group: commercial
  href: https://artifacts.apis.io/workmotion/plans/workmotion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workmotion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/workmotion/rate-limits/workmotion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workmotion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workmotion/finops/workmotion-finops.yml
  title: ''
  type: FinOps
  url: finops/workmotion-finops.yml
created: '2026-07-01'
description: WorkMotion is a global employment and Employer of Record (EOR) platform that lets companies compliantly hire, onboard, and pay international employees and contractors across 160+ countries. Its partner/Open API surfaces employee and contract data, onboarding workflows, absences and time-off, documents, employment cost calculations, and webhooks so HRIS and payroll systems can integrate with WorkMotion's managed employment infrastructure.
finops:
- has_sources: true
  method: generated
  name: WorkMotion Finops
  primary_unit: ''
  service_category: Human Resources
  slug: workmotion-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workmotion.png
layout: provider
modified: '2026-07-01'
name: WorkMotion
nav: Providers
network: true
overview: 'WorkMotion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Absences API, Contracts API, Cost Calculator API, and 4 more. Tagged areas include Employer of Record, Global Employment, Human Resources, Payroll, and Onboarding.


  The WorkMotion catalog on APIs.io includes 1 Spectral governance ruleset.


  WorkMotion''s developer surface includes authentication, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: WorkMotion Plans Pricing
  plan_count: 4
  slug: workmotion-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: WorkMotion Rate Limits
  slug: workmotion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: WorkMotion API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: workmotion-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.8
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.07
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.2
    developer_ergonomics: 15.1
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 24.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workmotion/workmotion-2026-09-02T170941.png
security:
- kind: authentication
  name: WorkMotion Authentication
  slug: workmotion-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WorkMotion Domain Security
  slug: workmotion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workmotion
tags:
- Employer of Record
- Global Employment
- Human Resources
- Payroll
- Onboarding
- Contractors
- Compliance
website: https://www.workmotion.com
---
