---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://gmapsscraper.io/api/v1
  baseurl_source: declared
  description: REST API for scraping Google Maps business data. Submit keyword scrape jobs, poll job status, download results as CSV, enrich website URLs with contact details and check remaining credits, authenticat
  name: GMaps Scraper API
  slug: gmapsscraper-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/gmapsscraper-io/rate-limits/gmapsscraper-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gmapsscraper-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gmapsscraper-io/plans/gmapsscraper-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gmapsscraper-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-io/rules/gmapsscraper-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gmapsscraper-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-io/json-ld/gmapsscraper-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gmapsscraper-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gmapsscraper-io/vocabulary/gmapsscraper-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gmapsscraper-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gmapsscraper-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-io/data-model/gmapsscraper-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gmapsscraper-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-io/conventions/gmapsscraper-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gmapsscraper-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/gmapsscraper-io/sandbox/gmapsscraper-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gmapsscraper-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/gmapsscraper-io/authentication/gmapsscraper-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gmapsscraper-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-io/lifecycle/gmapsscraper-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gmapsscraper-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-io/errors/gmapsscraper-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gmapsscraper-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-io/conformance/gmapsscraper-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gmapsscraper-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/gmapsscraper-io/overlays/gmapsscraper-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gmapsscraper-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gmapsscraper-io/llms/gmapsscraper-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gmapsscraper-io-llms.txt
- group: build
  href: https://artifacts.apis.io/gmapsscraper-io/mcp/gmapsscraper-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gmapsscraper-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gmapsscraper-io/mcp/gmapsscraper-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gmapsscraper-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/gmapsscraper-io/hosts/gmapsscraper-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gmapsscraper-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gmapsscraper-io/integrations/gmapsscraper-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gmapsscraper-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gmapsscraper-io/vendors/gmapsscraper-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gmapsscraper-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gmapsscraper-io/packages/gmapsscraper-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gmapsscraper-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gmapsscraper-io/packages/gmapsscraper-io-packages.yml
  title: ''
  type: Packages
  url: packages/gmapsscraper-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/gmapsscraper-io/security/gmapsscraper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gmapsscraper-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gmapsscraper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gmapsscraper.io/api/v1/docs
- group: company
  title: ''
  type: Blog
  url: https://gmapsscraper.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gmapsscraper
- group: commercial
  title: ''
  type: Pricing
  url: https://gmapsscraper.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://gmapsscraper.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gmapsscraper.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gmapsscraper.io/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://gmapsscraper.io/llms.txt
created: '2026-12-25'
description: GMaps Scraper (gmapsscraper.io, also styled GMapsScraper AI) is an online Google Maps scraper and lead-extraction service that pulls business listings -- names, addresses, phone numbers, emails, websites, ratings, reviews, categories, coordinates and opening hours -- and exports them to CSV/Excel. It offers a bearer-token REST API for submitting keyword scrape jobs, polling job status, downloading results and enriching websites with contact data, plus official JavaScript and Python SDKs and agent skills on GitHub.
image: https://gmapsscraper.io/opengraph-image.png
json_schemas:
- name: GetApiV1CreditsResponse
  property_count: 6
  slug: gmapsscraper-io-get-api-v1-credits-response
- name: GetApiV1JobsJobIdDownloadResponse
  property_count: 5
  slug: gmapsscraper-io-get-api-v1-jobs-job-id-download-response
- name: PostApiV1EnrichRequest
  property_count: 1
  slug: gmapsscraper-io-post-api-v1-enrich-request
- name: PostApiV1EnrichResponse
  property_count: 5
  slug: gmapsscraper-io-post-api-v1-enrich-response
- name: PostApiV1ScrapeRequest
  property_count: 3
  slug: gmapsscraper-io-post-api-v1-scrape-request
- name: PostApiV1ScrapeResponse
  property_count: 2
  slug: gmapsscraper-io-post-api-v1-scrape-response
jsonld:
- class_count: 8
  name: Gmapsscraper Io Context
  property_count: 18
  slug: gmapsscraper-io-context
layout: provider
mcp_servers:
- description: Official MCP server published by GMaps Scraper (gmapsscraper.io) as io.gmapsscraper/mcp in the official MCP registry. It is a local stdio server distributed on npm as @gmapsscraper/mcp; no hosted/remo
  name: GMaps Scraper MCP Server
  slug: gmaps-scraper-mcp-server
modified: '2026-12-25'
name: GMaps Scraper
nav: Providers
network: true
overview: 'GMaps Scraper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Google Maps, Web Scraping, Lead Generation, and Business Data.


  The GMaps Scraper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GMaps Scraper''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: GMaps Scraper Plans Pricing
  plan_count: 6
  slug: gmapsscraper-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 13
  name: GMaps Scraper Rate Limits
  slug: gmapsscraper-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: GMaps Scraper API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: gmapsscraper-io-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 41.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.04
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.0
    discoverability: 71.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GMaps Scraper Authentication
  slug: gmapsscraper-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GMaps Scraper Domain Security
  slug: gmapsscraper-io-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: enrich-business-contacts
  slug: gmapsscraper-io-enrich-business-contacts
  url: https://artifacts.apis.io/gmapsscraper-io/skills/gmapsscraper-io-enrich-business-contacts.md
- name: scrape-google-maps-leads
  slug: gmapsscraper-io-scrape-google-maps-leads
  url: https://artifacts.apis.io/gmapsscraper-io/skills/gmapsscraper-io-scrape-google-maps-leads.md
slug: gmapsscraper-io
tags:
- Company
- Google Maps
- Web Scraping
- Lead Generation
- Business Data
- Data Enrichment
- Local Business
website: https://gmapsscraper.io/
---
