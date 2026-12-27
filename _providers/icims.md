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
    operation_distinctiveness: distinct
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: iCIMS Agentic Access
  operation_count: 6
  slug: icims-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: The iCIMS Apply Framework API enables external systems to deliver candidate apply experiences and submit applications into the iCIMS Talent Cloud, supporting integrations with job boards, sourcing cha
  name: iCIMS Apply Framework API
  slug: icims-apply-framework-api
- description: The iCIMS Marketplace Integrations API enables certified partners to build, publish, and manage integrations with the iCIMS Talent Cloud across recruiting, onboarding, assessment, and background scree
  name: iCIMS Marketplace Integrations API
  slug: icims-marketplace-api
- baseURL: https://api.icims.com
  baseurl_source: spec
  description: Manage candidate workflows linking jobs and people.
  name: iCIMS Workflows API
  slug: icims-workflows-api
artifact_total: 13
collections:
- collection_type: open
  name: iCIMS Workflows API
  slug: open-icims-workflows-api
- collection_type: open
  name: iCIMS Workflows API
  slug: open-icims
common:
- group: commercial
  href: https://artifacts.apis.io/icims/plans/icims-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/icims-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/icims/rate-limits/icims-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/icims-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/icims/finops/icims-finops.yml
  title: ''
  type: FinOps
  url: finops/icims-finops.yml
- group: other
  href: https://artifacts.apis.io/icims/capabilities/icims-capability-edges.yml
  title: iCIMS Business Capability Map
  type: CapabilityMap
  url: capabilities/icims-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/icims/agentic-access/icims-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/icims-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/icims/security/icims-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/icims-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/icims/security/icims-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icims-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/icims/authentication/icims-authentication.yml
  title: ''
  type: Authentication
  url: authentication/icims-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iCIMS-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/icims
- group: start
  title: ''
  type: Portal
  url: https://developer-community.icims.com/
- group: company
  title: ''
  type: Website
  url: https://www.icims.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-community.icims.com/
- group: operate
  title: ''
  type: Support
  url: https://www.icims.com/support/
- group: build
  title: ''
  type: Integrations
  url: https://www.icims.com/products/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.icims.com/feed
created: '2025-01-08'
description: iCIMS is a leading talent cloud company providing applicant tracking and talent acquisition software. The iCIMS developer platform provides APIs for integrating with iCIMS Talent Cloud, enabling access to job postings, applicant workflows, candidate management, and hiring processes.
finops:
- has_sources: false
  method: generated
  name: iCIMS Finops
  primary_unit: request
  service_category: API
  slug: icims-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/icims.png
layout: provider
modified: '2026-05-19'
name: iCIMS
nav: Providers
network: true
overview: 'iCIMS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Workflows API, and 2 more. Tagged areas include Applicant Tracking, Human Resources, Recruiting, and Talent Acquisition.


  The iCIMS catalog on APIs.io includes 1 Spectral governance ruleset.


  iCIMS''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 11 more developer resources.'
plans:
- name: iCIMS Plans Pricing
  plan_count: 3
  slug: icims-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: iCIMS Rate Limits
  slug: icims-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: iCIMS API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: icims-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 18.8
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/icims/icims-2026-06-20T183152.png
security:
- kind: authentication
  name: iCIMS Authentication
  slug: icims-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: iCIMS Domain Security
  slug: icims-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: iCIMS Trust Center
  slug: icims-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
slug: icims
tags:
- Applicant Tracking
- Human Resources
- Recruiting
- Talent Acquisition
website: https://www.icims.com/
---
