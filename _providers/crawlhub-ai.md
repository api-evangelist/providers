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
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://api.crawlhub.ai
  baseurl_source: declared
  description: Crawlhub API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Crawlhub API
  slug: crawlhub-ai-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/crawlhub-ai/plans/crawlhub-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlhub-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/rules/crawlhub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/crawlhub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/json-ld/crawlhub-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crawlhub-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/vocabulary/crawlhub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crawlhub-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/data-model/crawlhub-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crawlhub-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/crawlhub-ai/changelog/crawlhub-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crawlhub-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/crawlhub-ai/authentication/crawlhub-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlhub-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/conformance/crawlhub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawlhub-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crawlhub-ai/llms/crawlhub-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlhub-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/crawlhub-ai/hosts/crawlhub-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crawlhub-ai-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://crawlhub.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crawlhub.ai/legal/privacy/
- group: start
  title: ''
  type: Login
  url: https://crawlhub.ai/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://crawlhub.ai/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://crawlhub.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.crawlhub.ai/getting-started/account/
- group: auth
  href: https://artifacts.apis.io/crawlhub-ai/security/crawlhub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlhub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawlhub.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developers.crawlhub.ai/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://crawlhub.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-09'
description: Crawlhub provides a web data platform offering residential, ISP, and data center proxies, along with SERP and web scraping APIs. Users can run their own scrapers on the proxy network or leverage ready‑made APIs to collect prices, rankings, reviews, and other public web data at scale. The service focuses on high‑volume, low‑latency data extraction for businesses needing reliable, geo‑distributed web access.
image: https://crawlhub.ai/images/og-crawlhub-v1.png
json_schemas:
- name: GetV1QueriesJobidResponse
  property_count: 3
  slug: crawlhub-ai-get-v1-queries-jobid-response
- name: GetV1QueriesResponse
  property_count: 3
  slug: crawlhub-ai-get-v1-queries-response
- name: PostJobsCallbackRequest
  property_count: 4
  slug: crawlhub-ai-post-jobs-callback-request
- name: PostJobsCallbackResponse
  property_count: 4
  slug: crawlhub-ai-post-jobs-callback-response
- name: PostV1QueriesRequest
  property_count: 4
  slug: crawlhub-ai-post-v1-queries-request
- name: PostV1QueriesResponse
  property_count: 4
  slug: crawlhub-ai-post-v1-queries-response
jsonld:
- class_count: 8
  name: Crawlhub Ai Context
  property_count: 15
  slug: crawlhub-ai-context
layout: provider
modified: '2026-12-09'
name: Crawlhub
nav: Providers
network: true
overview: 'Crawlhub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Proxies, and Web Scraping.


  The Crawlhub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Crawlhub''s developer surface includes changelog, authentication, support, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: Crawlhub Plans Pricing
  plan_count: 16
  slug: crawlhub-ai-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Crawlhub API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: crawlhub-ai-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 36.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Crawlhub Authentication
  slug: crawlhub-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Crawlhub Domain Security
  slug: crawlhub-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: crawlhub-ai
tags:
- Company
- Data
- Proxies
- Web Scraping
website: https://crawlhub.ai
---
