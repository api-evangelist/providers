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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 2
  name: Datablist Agentic Access
  operation_count: 16
  slug: datablist-agentic-access
  summary_line: 16 operations · 4 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.datablist.com
  baseurl_source: declared
  description: The Catalog API from Datablist, for catalog.
  name: Datablist Catalog API
  slug: datablist-catalog-api
- baseURL: https://api.datablist.com
  baseurl_source: declared
  description: Monthly allocation and top-up credits shared with the Datablist app.
  name: Datablist Credits API
  slug: datablist-credits-api
- baseURL: https://api.datablist.com
  baseurl_source: declared
  description: The Tasks API from Datablist, for tasks.
  name: Datablist Tasks API
  slug: datablist-tasks-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/datablist/agentic-access/datablist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datablist-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/datablist/plans/datablist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datablist-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datablist/rules/datablist-rules.yml
  title: ''
  type: Spectral
  url: rules/datablist-rules.yml
- group: design
  href: https://artifacts.apis.io/datablist/json-ld/datablist-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datablist-context.jsonld
- group: design
  href: https://artifacts.apis.io/datablist/vocabulary/datablist-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datablist-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datablist/data-model/datablist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datablist-data-model.yml
- group: design
  href: https://artifacts.apis.io/datablist/errors/datablist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datablist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datablist/conformance/datablist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datablist-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datablist/llms/datablist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datablist-llms.txt
- group: other
  href: https://artifacts.apis.io/datablist/hosts/datablist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datablist-hosts.yml
- group: other
  href: https://artifacts.apis.io/datablist/vendors/datablist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datablist-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.datablist.com/auth/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datablist.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datablist.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.datablist.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.datablist.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.datablist.com/docs/enrichments/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.datablist.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://platform.datablist.com/enrichments/overview.md
- group: auth
  href: https://artifacts.apis.io/datablist/authentication/datablist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datablist-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datablist/security/datablist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datablist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datablist.com
- group: docs
  title: ''
  type: Documentation
  url: https://platform.datablist.com/openapi/datablist-v1.yaml
created: '2026-12-05'
description: Datablist provides a B2B data enrichment and lead generation platform that aggregates, cleans, and enriches business contact information from multiple sources. Users can access the service via a RESTful API to retrieve company, person, and technographic data, supporting use cases such as sales prospecting, market research, and CRM enrichment. The API offers endpoints for searching leads, retrieving detailed profiles, and managing data pipelines, with comprehensive documentation and SDKs for easy integration.
image: https://www.datablist.com/images/home/datablist-screenshot.png
json_schemas:
- name: CreateSourceTaskRequest
  property_count: 4
  slug: datablist-create-source-task-request
- name: CreateTaskRequest
  property_count: 5
  slug: datablist-create-task-request
- name: Enrichment
  property_count: 11
  slug: datablist-enrichment
- name: Source
  property_count: 9
  slug: datablist-source
- name: SourceTask
  property_count: 13
  slug: datablist-source-task
- name: Task
  property_count: 14
  slug: datablist-task
jsonld:
- class_count: 60
  name: Datablist Context
  property_count: 259
  slug: datablist-context
layout: provider
modified: '2026-12-05'
name: Datablist
nav: Providers
network: true
overview: 'Datablist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Catalog API, Credits API, and Tasks API. Tagged areas include Company, Data Enrichment, Lead Generation, B2B, and Software-as-a-Service.


  The Datablist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Datablist''s developer surface includes signup flow, pricing, changelog, engineering blog, getting-started guide, API reference, authentication, and 16 more developer resources.'
plans:
- name: Datablist Plans Pricing
  plan_count: 4
  slug: datablist-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Datablist API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 4
  slug: datablist-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.77
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Datablist Authentication
  slug: datablist-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Datablist Domain Security
  slug: datablist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datablist
tags:
- Company
- Data Enrichment
- Lead Generation
- B2B
- Software-as-a-Service
website: https://www.datablist.com
---
