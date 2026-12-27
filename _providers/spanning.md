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
    openapi_examples: verified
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Spanning Agentic Access
  operation_count: 9
  slug: spanning-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: RESTful API for managing Spanning Backup for Microsoft 365. Region-specific endpoints (US, EU, AP, CA, UK) for user license management and data export operations. Authentication uses API tokens obtain
  name: Spanning Backup for Microsoft 365 API
  slug: spanning-microsoft365-api
- baseURL: https://api.spanningbackup.com
  baseurl_source: declared
  description: Data export management operations
  name: Spanning Exports API
  slug: spanning-exports-api
- baseURL: https://api.spanningbackup.com
  baseurl_source: declared
  description: Shared drive backup and export operations
  name: Spanning Shared Drives API
  slug: spanning-shared-drives-api
- baseURL: https://api.spanningbackup.com
  baseurl_source: declared
  description: User backup license management operations
  name: Spanning Users API
  slug: spanning-users-api
artifact_total: 20
collections:
- collection_type: open
  name: Spanning Backup for Google Workspace Exports API
  slug: open-spanning-exports-api
- collection_type: open
  name: Spanning Backup for Google Workspace API
  slug: open-spanning-google-workspace-api
- collection_type: open
  name: Spanning Backup for Google Workspace Exports Shared Drives API
  slug: open-spanning-shared-drives-api
- collection_type: open
  name: Spanning Backup for Google Workspace Exports Users API
  slug: open-spanning-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spanning/overview
- group: commercial
  href: https://artifacts.apis.io/spanning/plans/spanning-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spanning-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spanning/rate-limits/spanning-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spanning-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spanning/finops/spanning-finops.yml
  title: ''
  type: FinOps
  url: finops/spanning-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SpanningCloudApps/SB365-Powershell/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/SpanningCloudApps/SB365-Powershell/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/SpanningCloudApps/SB365-Powershell/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/spanning/agentic-access/spanning-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spanning-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spanning/security/spanning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spanning-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spanning/authentication/spanning-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spanning-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spanning-cloud-apps
- group: company
  title: ''
  type: Website
  url: https://spanning.com
- group: docs
  title: ''
  type: Documentation
  url: https://spanning.com/resources
- group: docs
  title: ''
  type: APIReference
  url: https://api.spanningbackup.com/index.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/SpanningCloudApps
- group: commercial
  title: ''
  type: Pricing
  url: https://spanning.com/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://www.spanning.com/partners/
created: '2026-03-27'
description: Spanning (by Kaseya) is a SaaS backup and recovery platform providing cloud-to-cloud data protection for Microsoft 365, Google Workspace, and Salesforce. It protects over 24,000 organizations and 2.5 million users with automated daily backups, unlimited on-demand backups, infinite retention, and granular point-in-time restore. Spanning exposes RESTful APIs for managing user licenses and exporting backed-up account data for Google Workspace and Microsoft 365.
examples:
- key_count: 4
  name: Spanning List Users Example
  slug: spanning-list-users-example
finops:
- has_sources: false
  method: generated
  name: Spanning Finops
  primary_unit: request
  service_category: API
  slug: spanning-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spanning.png
json_schemas:
- name: Spanning Backup User
  property_count: 8
  slug: spanning-user
json_structures:
- name: Spanning User Structure
  property_count: 0
  slug: spanning-user-structure
jsonld:
- class_count: 10
  name: Spanning Context
  property_count: 11
  slug: spanning-context
layout: provider
modified: '2026-05-19'
name: Spanning
nav: Providers
network: true
overview: 'Spanning publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Exports API, Shared Drives API, Users API, and 1 more. Tagged areas include Data Protection, SaaS Backup, Cloud Backup, Microsoft 365, and Google Workspace.


  The Spanning catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spanning''s developer surface includes authentication, documentation, API reference, GitHub presence, pricing, and 12 more developer resources.'
plans:
- name: Spanning Plans Pricing
  plan_count: 3
  slug: spanning-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Spanning Rate Limits
  slug: spanning-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spanning — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spanning-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: Spanning API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 5
  slug: spanning-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: -1.23
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.13
  coverage:
    artifact_dirs: 19
    catalog_earned: 67.2
    catalog_earned_first_party: 0.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 69.5
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spanning/spanning-2026-06-20T194245.png
security:
- kind: authentication
  name: Spanning Authentication
  slug: spanning-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Spanning Domain Security
  slug: spanning-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spanning
tags:
- Data Protection
- SaaS Backup
- Cloud Backup
- Microsoft 365
- Google Workspace
- Salesforce
website: https://spanning.com
---
