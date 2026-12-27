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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Muse Agentic Access
  operation_count: 4
  slug: themuse-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://www.themuse.com/api/public
  baseurl_source: declared
  description: Employer company profiles that back the job listings.
  name: The Muse Companies API
  slug: themuse-companies-api
- baseURL: https://www.themuse.com/api/public
  baseurl_source: declared
  description: Live job openings, searchable by category, level, company, and location.
  name: The Muse Jobs API
  slug: themuse-jobs-api
artifact_total: 17
collections:
- collection_type: open
  name: The Muse Public Companies API
  slug: open-themuse-companies-api
- collection_type: open
  name: The Muse Public Companies Jobs API
  slug: open-themuse-jobs-api
- collection_type: open
  name: The Muse Public API
  slug: open-themuse
common:
- group: design
  href: https://artifacts.apis.io/themuse/rules/themuse-rules.yml
  title: ''
  type: Spectral
  url: rules/themuse-rules.yml
- group: design
  href: https://artifacts.apis.io/themuse/json-ld/themuse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/themuse-context.jsonld
- group: design
  href: https://artifacts.apis.io/themuse/vocabulary/themuse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/themuse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/themuse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/themuse/data-model/themuse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/themuse-data-model.yml
- group: design
  href: https://artifacts.apis.io/themuse/errors/themuse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/themuse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/themuse/conformance/themuse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/themuse-conformance.yml
- group: other
  href: https://artifacts.apis.io/themuse/hosts/themuse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/themuse-hosts.yml
- group: other
  href: https://artifacts.apis.io/themuse/vendors/themuse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/themuse-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.themuse.com/user/terms
- group: start
  title: ''
  type: Sandbox
  url: https://www.themuse.com/profiles/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.themuse.com/user/privacy
- group: start
  title: ''
  type: Login
  url: https://www.themuse.com/user/login
- group: other
  title: ''
  type: Leadership
  url: https://www.themuse.com/profiles/cn/team/esg
- group: auth
  href: https://artifacts.apis.io/themuse/authentication/themuse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/themuse-authentication.yml
- group: agent
  href: https://artifacts.apis.io/themuse/agentic-access/themuse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/themuse-agentic-access.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-muse
- group: company
  title: ''
  type: Website
  url: https://www.themuse.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.themuse.com/developers/api/v2
- group: commercial
  href: https://artifacts.apis.io/themuse/plans/themuse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/themuse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/themuse/rate-limits/themuse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/themuse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/themuse/finops/themuse-finops.yml
  title: ''
  type: FinOps
  url: finops/themuse-finops.yml
- group: auth
  href: https://artifacts.apis.io/themuse/security/themuse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/themuse-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-11'
  detail: The developer documentation page renders via JavaScript and provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.themuse.com/developers/api/v2
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-11'
description: The Muse is a careers and company-profiles platform that helps people find jobs at companies whose values match their own. Its free, documented public REST API (v2) exposes hundreds of thousands of live job openings - searchable by category, experience level, company, and location - alongside rich employer company profiles (industry, size, locations, and behind-the-scenes content). An optional api_key raises rate limits. This makes The Muse a strong source for "job openings", jobs, careers, and recruiting use cases and for building job boards, career sites, and employer-branding integrations.
finops:
- has_sources: true
  method: generated
  name: The Muse Finops
  primary_unit: ''
  service_category: Careers and Recruiting Data
  slug: themuse-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/themuse.png
json_schemas:
- name: CompaniesResponse
  property_count: 8
  slug: themuse-companies-response
- name: Company
  property_count: 12
  slug: themuse-company
- name: Job
  property_count: 13
  slug: themuse-job
- name: JobsResponse
  property_count: 8
  slug: themuse-jobs-response
jsonld:
- class_count: 12
  name: Themuse Context
  property_count: 30
  slug: themuse-context
layout: provider
modified: '2026-08-08'
name: The Muse
nav: Providers
network: true
overview: 'The Muse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Companies API and Jobs API. Tagged areas include Job Postings, Job, Careers, Recruiting, and Employment.


  The The Muse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Muse''s developer surface includes sandbox, authentication, documentation, and 21 more developer resources.'
plans:
- name: The Muse Plans Pricing
  plan_count: 3
  slug: themuse-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: The Muse Rate Limits
  slug: themuse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: The Muse API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: themuse-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 18.8
      score: 21.8
      weight: 0.15
    base: 40.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.32
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 42.3
    discoverability: 67.9
    operational_transparency: 7.1
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/themuse/themuse-2026-06-20T195325.png
security:
- kind: authentication
  name: The Muse Authentication
  slug: themuse-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The Muse Domain Security
  slug: themuse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: themuse
tags:
- Job Postings
- Job
- Careers
- Recruiting
- Employment
- Company Profiles
- Job Search
- Hiring
- Human Resources
website: https://www.themuse.com
---
