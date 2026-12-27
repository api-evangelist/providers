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
    cli: three_quarters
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Trackly Agentic Access
  operation_count: 6
  slug: usetrackly-app-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://closeai.mba
  baseurl_source: declared
  description: List and search companies with hiring activity.
  name: Trackly Companies API
  slug: usetrackly-app-companies-api
- baseURL: https://closeai.mba
  baseurl_source: declared
  description: Search and retrieve job postings.
  name: Trackly Jobs API
  slug: usetrackly-app-jobs-api
- baseURL: https://closeai.mba
  baseurl_source: declared
  description: Authenticated user's profile and preferences.
  name: Trackly User API
  slug: usetrackly-app-user-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/usetrackly-app/capabilities/usetrackly-app-capability-edges.yml
  title: Trackly Business Capability Map
  type: CapabilityMap
  url: capabilities/usetrackly-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usetrackly-app/agentic-access/usetrackly-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usetrackly-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/usetrackly-app/plans/usetrackly-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usetrackly-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usetrackly-app/rules/usetrackly-app-rules.yml
  title: ''
  type: Spectral
  url: rules/usetrackly-app-rules.yml
- group: design
  href: https://artifacts.apis.io/usetrackly-app/json-ld/usetrackly-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usetrackly-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/usetrackly-app/vocabulary/usetrackly-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usetrackly-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usetrackly-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usetrackly-app/data-model/usetrackly-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usetrackly-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/usetrackly-app/cli/usetrackly-app-cli.yml
  title: ''
  type: CLI
  url: cli/usetrackly-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/usetrackly-app/changelog/usetrackly-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usetrackly-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/usetrackly-app/security/usetrackly-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/usetrackly-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/usetrackly-app/errors/usetrackly-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usetrackly-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usetrackly-app/conformance/usetrackly-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usetrackly-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usetrackly-app/llms/usetrackly-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usetrackly-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/usetrackly-app/well-known/usetrackly-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usetrackly-app-security.txt
- group: agent
  href: https://artifacts.apis.io/usetrackly-app/well-known/usetrackly-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usetrackly-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/usetrackly-app/hosts/usetrackly-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usetrackly-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/usetrackly-app/vendors/usetrackly-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usetrackly-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usetrackly.app/terms
- group: operate
  title: ''
  type: Support
  url: https://usetrackly.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usetrackly.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://usetrackly.app/pricing
- group: start
  title: ''
  type: Login
  url: https://usetrackly.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://usetrackly.app/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usetrackly.app/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://usetrackly.app/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://usetrackly.app/developers/reference
- group: auth
  href: https://artifacts.apis.io/usetrackly-app/authentication/usetrackly-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usetrackly-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usetrackly-app/security/usetrackly-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usetrackly-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usetrackly-app/security/usetrackly-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usetrackly-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usetrackly.app/
created: '2026-11-27'
description: Trackly (usetrackly.app) is a job search and application tracking platform designed for students, recent graduates, and MBA candidates. It helps users discover roles early, organize their applications, and apply quickly. The service is free to start and offers features like personalized job recommendations, application status tracking, and a streamlined workflow for managing the job hunt process.
image: https://usetrackly.app/brand/og-image.png
json_schemas:
- name: CompanyListCountsUnavailable
  property_count: 8
  slug: usetrackly-app-company-list-counts-unavailable
- name: CompanyList
  property_count: 6
  slug: usetrackly-app-company-list
- name: CompanySearch
  property_count: 11
  slug: usetrackly-app-company-search
- name: JobDetailResponse
  property_count: 2
  slug: usetrackly-app-job-detail-response
- name: JobList
  property_count: 13
  slug: usetrackly-app-job-list
- name: Me
  property_count: 2
  slug: usetrackly-app-me
jsonld:
- class_count: 31
  name: Usetrackly App Context
  property_count: 174
  slug: usetrackly-app-context
layout: provider
modified: '2026-11-27'
name: Trackly
nav: Providers
network: true
overview: 'Trackly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Companies API, Jobs API, and User API. Tagged areas include Job Search, Student Recruiting, AI Agents, and Career Page Monitoring.


  The Trackly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trackly''s developer surface includes CLI, changelog, support, pricing, documentation, API reference, authentication, and 24 more developer resources.'
plans:
- name: Trackly Plans Pricing
  plan_count: 5
  slug: usetrackly-app-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Trackly API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 3
  slug: usetrackly-app-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 18.4
      score: 32.0
      weight: 0.15
    base: 56.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.47
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Trackly Authentication
  slug: usetrackly-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Trackly Domain Security
  slug: usetrackly-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trackly Vulnerability Disclosure
  slug: usetrackly-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: list-jobs
  slug: usetrackly-app-listJobs
  url: https://artifacts.apis.io/usetrackly-app/skills/usetrackly-app-listJobs.md
slug: usetrackly-app
tags:
- Job Search
- Student Recruiting
- AI Agents
- Career Page Monitoring
website: https://usetrackly.app/
---
