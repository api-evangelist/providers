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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: paginated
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Prosci Agentic Access
  operation_count: 23
  slug: prosci-agentic-access
  summary_line: 23 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.prosci.com/v1
  baseurl_source: declared
  description: Assess individual and group change readiness using Prosci's ADKAR Model
  name: Prosci ADKAR Assessments API
  slug: prosci-adkar-assessments-api
- baseURL: https://api.prosci.com/v1
  baseurl_source: declared
  description: Create and manage change plans including communications, sponsorship, coaching, training, and resistance management
  name: Prosci Change Plans API
  slug: prosci-change-plans-api
- baseURL: https://api.prosci.com/v1
  baseurl_source: declared
  description: Organization-level change management maturity
  name: Prosci Organizations API
  slug: prosci-organizations-api
- baseURL: https://api.prosci.com/v1
  baseurl_source: declared
  description: Evaluate change initiative health using the Prosci Change Triangle
  name: Prosci PCT Assessments API
  slug: prosci-pct-assessments-api
- baseURL: https://api.prosci.com/v1
  baseurl_source: declared
  description: Manage change management projects
  name: Prosci Projects API
  slug: prosci-projects-api
- baseURL: https://api.prosci.com/v1
  baseurl_source: declared
  description: Assess and manage change risk
  name: Prosci Risk Assessment API
  slug: prosci-risk-assessment-api
- baseURL: https://api.prosci.com/v1
  baseurl_source: declared
  description: Manage stakeholders and impacted groups
  name: Prosci Stakeholders API
  slug: prosci-stakeholders-api
- baseURL: https://api.prosci.com/v1
  baseurl_source: declared
  description: Training programs and enrollment management
  name: Prosci Training API
  slug: prosci-training-api
artifact_total: 27
collections:
- collection_type: open
  name: Prosci Change Management ADKAR Assessments API
  slug: open-prosci-adkar-assessments-api
- collection_type: open
  name: Prosci Change Management API
  slug: open-prosci-change-management
- collection_type: open
  name: Prosci Change Management ADKAR Assessments Change Plans API
  slug: open-prosci-change-plans-api
- collection_type: open
  name: Prosci Change Management ADKAR Assessments Organizations API
  slug: open-prosci-organizations-api
- collection_type: open
  name: Prosci Change Management ADKAR Assessments PCT Assessments API
  slug: open-prosci-pct-assessments-api
- collection_type: open
  name: Prosci Change Management ADKAR Assessments Projects API
  slug: open-prosci-projects-api
- collection_type: open
  name: Prosci Change Management ADKAR Assessments Risk Assessment API
  slug: open-prosci-risk-assessment-api
- collection_type: open
  name: Prosci Change Management ADKAR Assessments Stakeholders API
  slug: open-prosci-stakeholders-api
- collection_type: open
  name: Prosci Change Management ADKAR Assessments Training API
  slug: open-prosci-training-api
common:
- group: commercial
  href: https://artifacts.apis.io/prosci/plans/prosci-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prosci-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prosci/rate-limits/prosci-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prosci-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prosci/finops/prosci-finops.yml
  title: ''
  type: FinOps
  url: finops/prosci-finops.yml
- group: other
  href: https://artifacts.apis.io/prosci/capabilities/prosci-capability-edges.yml
  title: Prosci Business Capability Map
  type: CapabilityMap
  url: capabilities/prosci-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/prosci/agentic-access/prosci-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prosci-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prosci/security/prosci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosci-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/prosci/authentication/prosci-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prosci-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prosci
- group: company
  title: ''
  type: Blog
  url: https://www.prosci.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prosci.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prosci.com/privacy
- group: company
  title: ''
  type: Website
  url: https://www.prosci.com
- group: other
  href: https://artifacts.apis.io/prosci/privacy/prosci-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prosci-privacy-policy.yml
created: '2024-01-20'
description: Prosci is a global leader in change management research, methodology, and solutions. They provide change management training, certification, tools, and consulting services to help organizations successfully implement change initiatives.
finops:
- has_sources: false
  method: generated
  name: Prosci Finops
  primary_unit: request
  service_category: API
  slug: prosci-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prosci.png
json_schemas:
- name: Prosci ADKAR Assessment
  property_count: 17
  slug: prosci-adkar-assessment
- name: Prosci Change Project
  property_count: 22
  slug: prosci-change-project
jsonld:
- class_count: 22
  name: Prosci Context
  property_count: 46
  slug: prosci-context
layout: provider
modified: '2026-05-19'
name: Prosci
nav: Providers
network: true
overview: 'Prosci publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including ADKAR Assessments API, Change Plans API, Organizations API, and 5 more. Tagged areas include Change Management, Methodology, and Training.


  The Prosci catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prosci''s developer surface includes authentication, engineering blog, and 11 more developer resources.'
plans:
- name: Prosci Plans Pricing
  plan_count: 3
  slug: prosci-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Prosci Rate Limits
  slug: prosci-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Prosci — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: prosci-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.57
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 9.8
    contract_quality: 67.8
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prosci/prosci-2026-08-17T124907.png
security:
- kind: authentication
  name: Prosci Authentication
  slug: prosci-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Prosci Domain Security
  slug: prosci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prosci
tags:
- Change Management
- Methodology
- Training
website: https://www.prosci.com
---
