---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AMZ Downloader Agentic Access
  operation_count: 9
  slug: amzdownloader-com-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://amzdownloader.com/api/v1
  baseurl_source: declared
  description: The Account API from AMZ Downloader — 1 operation(s) for account.
  name: AMZ Downloader Account API
  slug: amzdownloader-com-account-api
- baseURL: https://amzdownloader.com/api/v1
  baseurl_source: declared
  description: The Discovery API from AMZ Downloader — 3 operation(s) for discovery.
  name: AMZ Downloader Discovery API
  slug: amzdownloader-com-discovery-api
- baseURL: https://amzdownloader.com/api/v1
  baseurl_source: declared
  description: The Extraction API from AMZ Downloader — 3 operation(s) for extraction.
  name: AMZ Downloader Extraction API
  slug: amzdownloader-com-extraction-api
- baseURL: https://amzdownloader.com/api/v1
  baseurl_source: declared
  description: The Media API from AMZ Downloader — 2 operation(s) for media.
  name: AMZ Downloader Media API
  slug: amzdownloader-com-media-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/amzdownloader-com/agentic-access/amzdownloader-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amzdownloader-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/amzdownloader-com/plans/amzdownloader-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amzdownloader-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amzdownloader-com/rules/amzdownloader-com-rules.yml
  title: ''
  type: Spectral
  url: rules/amzdownloader-com-rules.yml
- group: design
  href: https://artifacts.apis.io/amzdownloader-com/json-ld/amzdownloader-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amzdownloader-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/amzdownloader-com/vocabulary/amzdownloader-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amzdownloader-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amzdownloader-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amzdownloader-com/data-model/amzdownloader-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amzdownloader-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/amzdownloader-com/conventions/amzdownloader-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amzdownloader-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/amzdownloader-com/conventions/amzdownloader-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amzdownloader-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/amzdownloader-com/authentication/amzdownloader-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amzdownloader-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/amzdownloader-com/errors/amzdownloader-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amzdownloader-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amzdownloader-com/conformance/amzdownloader-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amzdownloader-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/amzdownloader-com/hosts/amzdownloader-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amzdownloader-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/amzdownloader-com/vendors/amzdownloader-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amzdownloader-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amzdownloader.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amzdownloader.com/privacy
- group: start
  title: ''
  type: Login
  url: https://amzdownloader.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ecom-crawl
- group: operate
  title: ''
  type: ChangeLog
  url: https://amzdownloader.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://amzdownloader.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/amzdownloader-com/security/amzdownloader-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amzdownloader-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amzdownloader.com
- group: docs
  title: ''
  type: Documentation
  url: https://amzdownloader.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://amzdownloader.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://amzdownloader.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://amzdownloader.com/blog
created: '2026-11-10'
description: AMZ Downloader provides a RESTful service that extracts product images, variant images, and videos from Amazon listings. Users can paste an Amazon URL to preview media, download files, and export CSV links. The platform also offers an MCP for AI agents to access Amazon media tools, featuring free Chrome extension integration and comprehensive API documentation.
image: https://amzdownloader.com/thumbnail.png
json_schemas:
- name: ConversionResponse
  property_count: 5
  slug: amzdownloader-com-conversion-response
- name: JobResponse
  property_count: 7
  slug: amzdownloader-com-job-response
- name: MediaResponse
  property_count: 6
  slug: amzdownloader-com-media-response
- name: UsageResponse
  property_count: 0
  slug: amzdownloader-com-usage-response
jsonld:
- class_count: 5
  name: Amzdownloader Com Context
  property_count: 16
  slug: amzdownloader-com-context
layout: provider
modified: '2026-11-10'
name: AMZ Downloader
nav: Providers
network: true
overview: 'AMZ Downloader publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Discovery API, Extraction API, and 1 more. Tagged areas include Company, Media, Amazon, and Downloader.


  The AMZ Downloader catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AMZ Downloader''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: AMZ Downloader Plans Pricing
  plan_count: 2
  slug: amzdownloader-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: AMZ Downloader API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: amzdownloader-com-rules
score:
  band: developing
  composite: 46.8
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
    base: 46.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.8
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 43.6
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amzdownloader-com/amzdownloader-com-2026-12-08T192202.png
security:
- kind: authentication
  name: AMZ Downloader Authentication
  slug: amzdownloader-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AMZ Downloader Domain Security
  slug: amzdownloader-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: amzdownloader-com-get-and-convert-media
  slug: amzdownloader-com-get-and-convert-media
  url: https://artifacts.apis.io/amzdownloader-com/skills/amzdownloader-com-get-and-convert-media.md
- name: amzdownloader-com-scrape-product
  slug: amzdownloader-com-scrape-product
  url: https://artifacts.apis.io/amzdownloader-com/skills/amzdownloader-com-scrape-product.md
slug: amzdownloader-com
tags:
- Company
- Media
- Amazon
- Downloader
website: https://amzdownloader.com
---
