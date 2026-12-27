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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Scrapewise provides web scraping and price intelligence APIs as documented in the API reference.
  name: Scrapewise API
  slug: scrapewise-api
- baseURL: https://portal.scrapewise.ai/api/scraper-api
  baseurl_source: declared
  description: 'Scrapewise API as documented publicly: 87 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Scrapewise API
  slug: scrapewise-ai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/scrapewise-ai/plans/scrapewise-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapewise-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrapewise-ai/rules/scrapewise-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapewise-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapewise-ai/json-ld/scrapewise-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapewise-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapewise-ai/vocabulary/scrapewise-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapewise-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scrapewise-ai/data-model/scrapewise-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapewise-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scrapewise-ai/changelog/scrapewise-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scrapewise-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/scrapewise-ai/conventions/scrapewise-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scrapewise-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/scrapewise-ai/conventions/scrapewise-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scrapewise-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scrapewise-ai/authentication/scrapewise-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapewise-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/scrapewise-ai/conformance/scrapewise-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapewise-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrapewise-ai/llms/scrapewise-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrapewise-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/scrapewise-ai/hosts/scrapewise-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapewise-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapewise.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://scrapewise.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapewise.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://scrapewise.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.scrapewise.ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.scrapewise.ai/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scrapewise.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scrapewise.ai/reference/api
- group: auth
  href: https://artifacts.apis.io/scrapewise-ai/security/scrapewise-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapewise-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrapewise.ai/
created: '2026-11-23'
description: Scrapewise is a pay-as-you-go web data platform offering ready-to-use data APIs for Amazon, Walmart, Google, YouTube, and ChatGPT, along with AI scrapers that turn public websites into structured data. Users can access the REST API directly or via an MCP server for AI agents, with a free tier of five requests and no credit card required. The service emphasizes compliance with web scraping legality and provides tools for competitor price tracking, product data extraction, and marketplace monitoring.
image: https://scrapewise.ai/img/hero/hero_img.png
json_schemas:
- name: GetApiScraperDataReapplyRulesActiveResponse
  property_count: 21
  slug: scrapewise-ai-get-api-scraper-data-reapply-rules-active-response
- name: GetApiScraperGroupIdMatchExportLatestResponse
  property_count: 22
  slug: scrapewise-ai-get-api-scraper-group-id-match-export-latest-response
- name: GetApiScraperGroupIdMatchRunsRunidGradeResponse
  property_count: 22
  slug: scrapewise-ai-get-api-scraper-group-id-match-runs-runid-grade-response
- name: PostApiScraperDataJobJobidReapplyRulesCancelResponse
  property_count: 21
  slug: scrapewise-ai-post-api-scraper-data-job-jobid-reapply-rules-cancel-response
- name: PutApiScraperGroupIdMatchExportAutoResponse
  property_count: 16
  slug: scrapewise-ai-put-api-scraper-group-id-match-export-auto-response
- name: PutApiScraperGroupRequest
  property_count: 25
  slug: scrapewise-ai-put-api-scraper-group-request
jsonld:
- class_count: 99
  name: Scrapewise Ai Context
  property_count: 210
  slug: scrapewise-ai-context
layout: provider
modified: '2026-11-23'
name: Scrapewise
nav: Providers
network: true
overview: 'Scrapewise is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Web Data, API Platform, Web Scraping, AI Tools, and Competitive Intelligence.


  The Scrapewise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scrapewise''s developer surface includes changelog, authentication, support, pricing, documentation, API reference, and 16 more developer resources.'
plans:
- name: Scrapewise Plans Pricing
  plan_count: 2
  slug: scrapewise-ai-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Scrapewise API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: scrapewise-ai-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 35.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Scrapewise Authentication
  slug: scrapewise-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scrapewise Domain Security
  slug: scrapewise-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scrapewise-ai
tags:
- Web Data
- API Platform
- Web Scraping
- AI Tools
- Competitive Intelligence
- Company
website: https://scrapewise.ai/
---
