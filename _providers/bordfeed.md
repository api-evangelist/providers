---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Bordfeed Agentic Access
  operation_count: 23
  slug: bordfeed-agentic-access
  summary_line: 23 operations · 4 acting
api_count: 2
apis:
- baseURL: https://bordfeed.com/api/v1
  baseurl_source: declared
  description: The Billing API from Bordfeed, for billing.
  name: Bordfeed Billing API
  slug: bordfeed-billing-api
- baseURL: https://bordfeed.com/api/v1
  baseurl_source: declared
  description: The Companies API from Bordfeed, for companies.
  name: Bordfeed Companies API
  slug: bordfeed-companies-api
- baseURL: https://bordfeed.com/api/v1
  baseurl_source: declared
  description: The Feeds API from Bordfeed, for feeds.
  name: Bordfeed Feeds API
  slug: bordfeed-feeds-api
- baseURL: https://bordfeed.com/api/v1
  baseurl_source: declared
  description: The Jobs API from Bordfeed, for jobs.
  name: Bordfeed Jobs API
  slug: bordfeed-jobs-api
- baseURL: https://bordfeed.com/api/v1
  baseurl_source: declared
  description: The Search API from Bordfeed, for search.
  name: Bordfeed Search API
  slug: bordfeed-search-api
- baseURL: https://bordfeed.com/api/v1
  baseurl_source: declared
  description: The System API from Bordfeed, for system.
  name: Bordfeed System API
  slug: bordfeed-system-api
- baseURL: https://bordfeed.com/api/v1
  baseurl_source: declared
  description: The Templates API from Bordfeed, for templates.
  name: Bordfeed Templates API
  slug: bordfeed-templates-api
artifact_total: 24
asyncapis:
- description: ''
  name: Bordfeed Webhooks
  slug: bordfeed-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bordfeed/capabilities/bordfeed-capability-edges.yml
  title: Bordfeed Business Capability Map
  type: CapabilityMap
  url: capabilities/bordfeed-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bordfeed/agentic-access/bordfeed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bordfeed-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bordfeed/plans/bordfeed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bordfeed-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bordfeed/rules/bordfeed-rules.yml
  title: ''
  type: Spectral
  url: rules/bordfeed-rules.yml
- group: design
  href: https://artifacts.apis.io/bordfeed/json-ld/bordfeed-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bordfeed-context.jsonld
- group: design
  href: https://artifacts.apis.io/bordfeed/vocabulary/bordfeed-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bordfeed-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bordfeed/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bordfeed/asyncapi/bordfeed-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bordfeed-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bordfeed/data-model/bordfeed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bordfeed-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bordfeed/changelog/bordfeed-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bordfeed-changelog.yml
- group: design
  href: https://artifacts.apis.io/bordfeed/conventions/bordfeed-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bordfeed-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bordfeed/authentication/bordfeed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bordfeed-authentication.yml
- group: design
  href: https://artifacts.apis.io/bordfeed/errors/bordfeed-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bordfeed-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bordfeed/conformance/bordfeed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bordfeed-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bordfeed/llms/bordfeed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bordfeed-llms.txt
- group: agent
  href: https://artifacts.apis.io/bordfeed/well-known/bordfeed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bordfeed-well-known.yml
- group: other
  href: https://artifacts.apis.io/bordfeed/hosts/bordfeed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bordfeed-hosts.yml
- group: other
  href: https://artifacts.apis.io/bordfeed/vendors/bordfeed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bordfeed-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bordfeed.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bordfeed.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://bordfeed.com/pricing
- group: start
  title: ''
  type: Login
  url: https://bordfeed.com/auth/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://bordfeed.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://bordfeed.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://bordfeed.com/docs/api
- group: auth
  href: https://artifacts.apis.io/bordfeed/security/bordfeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bordfeed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bordfeed.com
- group: docs
  title: ''
  type: Documentation
  url: https://bordfeed.com/docs
created: '2026-12-04'
description: Bordfeed provides a job data API that aggregates job postings from employer career pages and ATS boards into clean, structured data. It offers REST endpoints, feeds, webhooks, and an MCP for developers to build job boards, newsletters, recruiting tools, and AI agents without maintaining their own scraping pipelines. The service includes free tier access, paid plans, and extensive documentation.
image: https://bordfeed.com/og-image
json_schemas:
- name: CompanyBrief
  property_count: 11
  slug: bordfeed-company-brief
- name: Company
  property_count: 35
  slug: bordfeed-company
- name: FeedFilters
  property_count: 49
  slug: bordfeed-feed-filters
- name: Job
  property_count: 92
  slug: bordfeed-job
- name: JobSummary
  property_count: 78
  slug: bordfeed-job-summary
- name: TrendingCompanyBrief
  property_count: 12
  slug: bordfeed-trending-company-brief
jsonld:
- class_count: 26
  name: Bordfeed Context
  property_count: 196
  slug: bordfeed-context
layout: provider
modified: '2026-12-04'
name: Bordfeed
nav: Providers
network: true
overview: 'Bordfeed publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Billing API, Companies API, Feeds API, and 4 more. Tagged areas include Job Data, Recruiting, Webhook, and MCP.


  The Bordfeed catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bordfeed''s developer surface includes changelog, authentication, pricing, engineering blog, API reference, documentation, and 22 more developer resources.'
plans:
- name: Bordfeed Plans Pricing
  plan_count: 4
  slug: bordfeed-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Bordfeed API Rules
  rule_count: 66
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 14
  slug: bordfeed-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.75
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 78.1
    developer_ergonomics: 32.0
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bordfeed Authentication
  slug: bordfeed-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Bordfeed Domain Security
  slug: bordfeed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: bordfeed-create-and-manage-feed
  slug: bordfeed-create-and-manage-feed
  url: https://artifacts.apis.io/bordfeed/skills/bordfeed-create-and-manage-feed.md
- name: bordfeed-manage-feeds
  slug: bordfeed-manage-feeds
  url: https://artifacts.apis.io/bordfeed/skills/bordfeed-manage-feeds.md
- name: bordfeed-search-and-get-job
  slug: bordfeed-search-and-get-job
  url: https://artifacts.apis.io/bordfeed/skills/bordfeed-search-and-get-job.md
- name: bordfeed-search-and-retrieve-job
  slug: bordfeed-search-and-retrieve-job
  url: https://artifacts.apis.io/bordfeed/skills/bordfeed-search-and-retrieve-job.md
slug: bordfeed
tags:
- Job Data
- Recruiting
- Webhook
- MCP
website: https://bordfeed.com
---
