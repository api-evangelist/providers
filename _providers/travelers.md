---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Travelers Agentic Access
  operation_count: 8
  slug: travelers-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.travelers.com/v1
  baseurl_source: declared
  description: Business insurance claim reporting and management
  name: Travelers Claims API
  slug: travelers-claims-api
- baseURL: https://api.travelers.com/v1
  baseurl_source: declared
  description: Policy information and management
  name: Travelers Policies API
  slug: travelers-policies-api
- baseURL: https://api.travelers.com/v1
  baseurl_source: declared
  description: Commercial insurance quoting and policy pricing
  name: Travelers Quoting API
  slug: travelers-quoting-api
artifact_total: 21
collections:
- collection_type: open
  name: Travelers Claims API
  slug: open-travelers-claims-api
- collection_type: open
  name: Travelers Claims Policies API
  slug: open-travelers-policies-api
- collection_type: open
  name: Travelers Claims Quoting API
  slug: open-travelers-quoting-api
- collection_type: open
  name: Travelers API
  slug: open-travelers
common:
- group: commercial
  href: https://artifacts.apis.io/travelers/plans/travelers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/travelers-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/travelers/rate-limits/travelers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/travelers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/travelers/finops/travelers-finops.yml
  title: ''
  type: FinOps
  url: finops/travelers-finops.yml
- group: other
  href: https://artifacts.apis.io/travelers/capabilities/travelers-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/travelers-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/travelers/agentic-access/travelers-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/travelers-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/travelers/security/travelers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelers-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/travelers/authentication/travelers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/travelers-authentication.yml
- group: auth
  href: https://artifacts.apis.io/travelers/scopes/travelers-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/travelers-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Travelers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/travelers
- group: company
  title: ''
  type: Website
  url: https://www.travelers.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.travelers.com/s/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.travelers.com/s/apis
- group: start
  title: ''
  type: Signup
  url: https://developer.travelers.com/s/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.travelers.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/travelers
created: '2026-05-03'
description: Travelers is one of the largest property casualty insurance companies in the United States and a Fortune 500 company. Through their developer portal, Travelers provides APIs for business insurance claim reporting, commercial quoting, and policy management to enable agents, brokers, and partners to programmatically manage insurance workflows.
examples:
- key_count: 2
  name: Travelers Report Claim Example
  slug: travelers-report-claim-example
- key_count: 2
  name: Travelers Request Quote Example
  slug: travelers-request-quote-example
finops:
- has_sources: true
  method: generated
  name: Travelers Finops
  primary_unit: ''
  service_category: Insurance
  slug: travelers-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/travelers.png
json_schemas:
- name: Travelers Insurance Claim
  property_count: 10
  slug: travelers-claim
json_structures:
- name: Travelers Claim Structure
  property_count: 0
  slug: travelers-claim-structure
jsonld:
- class_count: 40
  name: Travelers Context
  property_count: 0
  slug: travelers-context
layout: provider
modified: '2026-05-19'
name: Travelers
nav: Providers
network: true
overview: 'Travelers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Claims API, Policies API, and Quoting API. Tagged areas include Insurance, Property and Casualty, Commercial Insurance, Claims, and Fintech.


  The Travelers catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Travelers'' developer surface includes authentication, documentation, signup flow, and 13 more developer resources.'
plans:
- name: Travelers Plans Pricing
  plan_count: 1
  slug: travelers-plans-pricing
press:
- date: ''
  title: Travelers Q4 2025 Earnings Call Transcript
  url: https://fortune.com/company/travelers-cos/earnings/q4-2025/
- date: ''
  title: 'Travelers CEO: Agentic AI Embedded in Operations Today ...'
  url: https://news.ambest.com/newscontent.aspx?AltSrc=23&RefNum=272105
- date: ''
  title: Travelers says it invested $1.5B in AI, tech initiatives in 2025
  url: https://hartfordbusiness.com/article/travelers-says-it-invested-1-5b-in-ai-tech-initiatives-in-2025/
- date: ''
  title: Company news
  url: https://www.pia.org/GIA/nj/company-news.php
- date: ''
  title: Travelers partners with Anthropic to expand AI assistants ...
  url: https://hartfordbusiness.com/article/travelers-partners-with-anthropic-to-expand-ai-assistants-companywide/
random_paper: 4
rate_limits:
- limit_count: 1
  name: Travelers Rate Limits
  slug: travelers-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Travelers — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: travelers-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Travelers API Rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 7
  slug: travelers-rules
scopes:
- name: Travelers Scopes
  scope_count: 5
  slug: travelers-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 16.6
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.9
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 65.9
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 37.3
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
    score: 24.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/travelers/travelers-2026-06-20T195635.png
security:
- kind: authentication
  name: Travelers Authentication
  slug: travelers-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Travelers Domain Security
  slug: travelers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: travelers
tags:
- Insurance
- Property and Casualty
- Commercial Insurance
- Claims
- Fintech
- Fortune 500
- Agency Distribution
- Auto Insurance
- Bond and Specialty
- Business Insurance
- Cyber Insurance
- Dow Jones Industrial Average
- Homeowners
- Personal Insurance
- Risk Management
- Surety
- Telematics
- Workers Compensation
website: https://www.travelers.com/
---
