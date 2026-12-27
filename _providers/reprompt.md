---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Reprompt Agentic Access
  operation_count: 21
  slug: reprompt-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 3
apis:
- description: 'Given an address, returns the location of every entrance, the access points needed to reach it, and building and compound context. Documented as a guide; no machine-readable contract is published for '
  name: Reprompt Entrances API
  slug: reprompt-entrances-api
- baseURL: https://api.repromptai.com/v1/{org}
  baseurl_source: declared
  description: The attributes API from Reprompt, for attributes.
  name: Reprompt Attributes API
  slug: reprompt-attributes-api
- baseURL: https://api.repromptai.com/v1/{org}
  baseurl_source: declared
  description: The batches API from Reprompt, for batches.
  name: Reprompt Batches API
  slug: reprompt-batches-api
- baseURL: https://api.reprompt.io/v2
  baseurl_source: declared
  description: Use AI to enrich place data with various attributes
  name: Reprompt Enrichments API
  slug: reprompt-enrichments-api
- baseURL: https://api.repromptai.com/v1/{org}
  baseurl_source: declared
  description: The exports API from Reprompt, for exports.
  name: Reprompt Exports API
  slug: reprompt-exports-api
- baseURL: https://api.repromptai.com/v1/{org}
  baseurl_source: declared
  description: The jobs API from Reprompt, for jobs.
  name: Reprompt Jobs API
  slug: reprompt-jobs-api
- baseURL: https://api.repromptai.com/v1/{org}
  baseurl_source: declared
  description: The Place Enrichment API from Reprompt, for place enrichment.
  name: Reprompt Place Enrichment API
  slug: reprompt-place-enrichment-api
- baseURL: https://api.repromptai.com/v1
  baseurl_source: declared
  description: The Search & Answers API from Reprompt, for search & answers.
  name: Reprompt Search & Answers API
  slug: reprompt-search-answers-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/reprompt/agentic-access/reprompt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reprompt-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/reprompt/rate-limits/reprompt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reprompt-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/reprompt/rules/reprompt-rules.yml
  title: ''
  type: Spectral
  url: rules/reprompt-rules.yml
- group: design
  href: https://artifacts.apis.io/reprompt/json-ld/reprompt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reprompt-context.jsonld
- group: design
  href: https://artifacts.apis.io/reprompt/vocabulary/reprompt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reprompt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reprompt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reprompt/data-model/reprompt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reprompt-data-model.yml
- group: operate
  href: https://artifacts.apis.io/reprompt/changelog/reprompt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reprompt-changelog.yml
- group: design
  href: https://artifacts.apis.io/reprompt/conventions/reprompt-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reprompt-conventions.yml
- group: design
  href: https://artifacts.apis.io/reprompt/conventions/reprompt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reprompt-conventions.yml
- group: design
  href: https://artifacts.apis.io/reprompt/lifecycle/reprompt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reprompt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reprompt/errors/reprompt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reprompt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reprompt/conformance/reprompt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reprompt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reprompt/llms/reprompt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reprompt-llms.txt
- group: other
  href: https://artifacts.apis.io/reprompt/hosts/reprompt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reprompt-hosts.yml
- group: other
  href: https://artifacts.apis.io/reprompt/vendors/reprompt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reprompt-vendors.yml
- group: build
  href: https://artifacts.apis.io/reprompt/packages/reprompt-packages.yml
  title: ''
  type: SDKs
  url: packages/reprompt-packages.yml
- group: build
  href: https://artifacts.apis.io/reprompt/packages/reprompt-packages.yml
  title: ''
  type: Packages
  url: packages/reprompt-packages.yml
- group: auth
  href: https://artifacts.apis.io/reprompt/authentication/reprompt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reprompt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reprompt/security/reprompt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reprompt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repromptai.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.repromptai.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.repromptai.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.repromptai.com/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://repromptai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reprompt
- group: start
  title: ''
  type: SignUp
  url: https://app.repromptai.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.repromptai.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repromptai.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repromptai.com/legal
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.repromptai.com/changelog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reprompt/
- group: company
  title: ''
  type: About
  url: https://repromptai.com/about
- group: other
  title: ''
  type: Subprocessors
  url: https://repromptai.com/legal
created: '2026-12-23'
description: 'Reprompt (Reprompt AI, Y Combinator) builds AI research agents for business and place data: it enriches places and businesses with live operating status, location attributes, KYB/risk and identity signals drawn from web, social, government and news sources, and sells custom datasets for fintech, last-mile delivery, location services, retail, advertising and travel. Its developer API covers synchronous and batch place enrichment, CSV exports, building entrances, and web Search and Ask endpoints that return normalized, source-backed results. The company''s website states that Reprompt has been acquired by Rippling.'
image: https://repromptai.com/apple-touch-icon.png
json_schemas:
- name: AskResponse
  property_count: 3
  slug: reprompt-ask-response
- name: ExportStatusResponse
  property_count: 11
  slug: reprompt-export-status-response
- name: PlaceBatchPayload
  property_count: 7
  slug: reprompt-place-batch-payload
- name: PlaceJob
  property_count: 6
  slug: reprompt-place-job
- name: QueryRequest
  property_count: 1
  slug: reprompt-query-request
- name: ReprocessBatchRequest
  property_count: 6
  slug: reprompt-reprocess-batch-request
- name: ReprocessJobRequest
  property_count: 5
  slug: reprompt-reprocess-job-request
- name: SearchResponse
  property_count: 4
  slug: reprompt-search-response
- name: SubmittedPlaceBatchResponse
  property_count: 6
  slug: reprompt-submitted-place-batch-response
- name: V2AttributesResponse
  property_count: 2
  slug: reprompt-v2-attributes-response
- name: V2EnrichRequest
  property_count: 3
  slug: reprompt-v2-enrich-request
jsonld:
- class_count: 56
  name: Reprompt Context
  property_count: 266
  slug: reprompt-context
layout: provider
modified: '2026-12-23'
name: Reprompt
nav: Providers
network: true
overview: 'Reprompt publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Attributes API, Batches API, Enrichments API, and 5 more. Tagged areas include Company, Place Data, Data Enrichment, Business Data, and Location Data.


  The Reprompt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reprompt''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 27 more developer resources.'
plans:
- name: Reprompt Plans Pricing
  plan_count: 0
  slug: reprompt-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Reprompt Rate Limits
  slug: reprompt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Reprompt API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 10
  slug: reprompt-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.26
  coverage:
    artifact_dirs: 26
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 50.6
    discoverability: 78.6
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Reprompt Authentication
  slug: reprompt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reprompt Domain Security
  slug: reprompt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: reprompt-batch-place-enrichment
  slug: reprompt-batch-place-enrichment
  url: https://artifacts.apis.io/reprompt/skills/reprompt-batch-place-enrichment.md
- name: reprompt-csv-export
  slug: reprompt-csv-export
  url: https://artifacts.apis.io/reprompt/skills/reprompt-csv-export.md
- name: reprompt-search-and-ask
  slug: reprompt-search-and-ask
  url: https://artifacts.apis.io/reprompt/skills/reprompt-search-and-ask.md
slug: reprompt
tags:
- Company
- Place Data
- Data Enrichment
- Business Data
- Location Data
- KYB
- Web Search
- AI Agents
- Geospatial
website: https://repromptai.com
---
