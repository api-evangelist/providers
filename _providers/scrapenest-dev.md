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
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: ScrapeNest Agentic Access
  operation_count: 16
  slug: scrapenest-dev-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://scrapenest.dev
  baseurl_source: declared
  description: The key and account behind a call.
  name: ScrapeNest Account API
  slug: scrapenest-dev-account-api
- baseURL: https://scrapenest.dev
  baseurl_source: declared
  description: Transcripts of audio and video URLs.
  name: ScrapeNest Audio API
  slug: scrapenest-dev-audio-api
- baseURL: https://scrapenest.dev
  baseurl_source: declared
  description: Live US gas station prices.
  name: ScrapeNest Gas prices API
  slug: scrapenest-dev-gas-prices-api
- baseURL: https://scrapenest.dev
  baseurl_source: declared
  description: Reviews for a Google Maps place.
  name: ScrapeNest Google Maps API
  slug: scrapenest-dev-google-maps-api
- baseURL: https://scrapenest.dev
  baseurl_source: declared
  description: Poll or cancel async runs.
  name: ScrapeNest Runs API
  slug: scrapenest-dev-runs-api
- baseURL: https://scrapenest.dev
  baseurl_source: declared
  description: Pages, batches, screenshots and PDFs from any URL.
  name: ScrapeNest Scrape API
  slug: scrapenest-dev-scrape-api
- baseURL: https://scrapenest.dev
  baseurl_source: declared
  description: Web search, deep search and answers with cited sources.
  name: ScrapeNest Search API
  slug: scrapenest-dev-search-api
- baseURL: https://scrapenest.dev
  baseurl_source: declared
  description: Text translation.
  name: ScrapeNest Translate API
  slug: scrapenest-dev-translate-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/scrapenest-dev/capabilities/scrapenest-dev-capability-edges.yml
  title: ScrapeNest Business Capability Map
  type: CapabilityMap
  url: capabilities/scrapenest-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrapenest-dev/agentic-access/scrapenest-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapenest-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scrapenest-dev/plans/scrapenest-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapenest-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrapenest-dev/rules/scrapenest-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapenest-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapenest-dev/json-ld/scrapenest-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapenest-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapenest-dev/vocabulary/scrapenest-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapenest-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scrapenest-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrapenest-dev/data-model/scrapenest-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapenest-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scrapenest-dev/changelog/scrapenest-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scrapenest-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/scrapenest-dev/security/scrapenest-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/scrapenest-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scrapenest-dev/authentication/scrapenest-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapenest-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/scrapenest-dev/errors/scrapenest-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapenest-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapenest-dev/conformance/scrapenest-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapenest-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrapenest-dev/llms/scrapenest-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrapenest-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/scrapenest-dev/well-known/scrapenest-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scrapenest-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/scrapenest-dev/well-known/scrapenest-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrapenest-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrapenest-dev/hosts/scrapenest-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapenest-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrapenest-dev/vendors/scrapenest-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrapenest-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapenest.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://scrapenest.dev/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scrapenest.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapenest.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://scrapenest.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://scrapenest.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://scrapenest.dev/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://scrapenest.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://scrapenest.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://scrapenest.dev/docs#mcp
- group: docs
  title: ''
  type: APIReference
  url: https://scrapenest.dev/reference
- group: auth
  href: https://artifacts.apis.io/scrapenest-dev/security/scrapenest-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scrapenest-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scrapenest-dev/security/scrapenest-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapenest-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrapenest.dev/
created: '2026-11-23'
description: ScrapeNest provides a web scraping and search API that returns clean JSON for AI agents and developers. It offers multi‑engine web search, URL scraping that bypasses anti‑bot measures, Google Maps reviews extraction, audio transcription, and translation across 28 languages. All endpoints are billed per credit and can be accessed via a single bearer token.
image: https://scrapenest.dev/static/og-default.png
json_schemas:
- name: AnswerRequest
  property_count: 22
  slug: scrapenest-dev-answer-request
- name: DeepSearchRequest
  property_count: 22
  slug: scrapenest-dev-deep-search-request
- name: ScrapeUrlRequest
  property_count: 31
  slug: scrapenest-dev-scrape-url-request
- name: ScrapeUrlResponse
  property_count: 27
  slug: scrapenest-dev-scrape-url-response
- name: ScreenshotRequest
  property_count: 15
  slug: scrapenest-dev-screenshot-request
- name: SearchRequest
  property_count: 20
  slug: scrapenest-dev-search-request
jsonld:
- class_count: 43
  name: Scrapenest Dev Context
  property_count: 208
  slug: scrapenest-dev-context
layout: provider
modified: '2026-11-23'
name: ScrapeNest
nav: Providers
network: true
overview: 'ScrapeNest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Audio API, Gas prices API, and 5 more. Tagged areas include Web Scraping, SERP, AI Agents, Maps Reviews, and Audio Transcripts.


  The ScrapeNest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScrapeNest''s developer surface includes changelog, authentication, support, pricing, documentation, engineering blog, getting-started guide, and 25 more developer resources.'
plans:
- name: ScrapeNest Plans Pricing
  plan_count: 5
  slug: scrapenest-dev-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: ScrapeNest API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: scrapenest-dev-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.72
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ScrapeNest Authentication
  slug: scrapenest-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ScrapeNest Domain Security
  slug: scrapenest-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ScrapeNest Vulnerability Disclosure
  slug: scrapenest-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: scrapenest-dev-audio-transcript
  slug: scrapenest-dev-audio-transcript
  url: https://artifacts.apis.io/scrapenest-dev/skills/scrapenest-dev-audio-transcript.md
- name: scrapenest-dev-monitor-or-cancel-run
  slug: scrapenest-dev-monitor-or-cancel-run
  url: https://artifacts.apis.io/scrapenest-dev/skills/scrapenest-dev-monitor-or-cancel-run.md
- name: scrapenest-dev-scrape-url-workflow
  slug: scrapenest-dev-scrape-url-workflow
  url: https://artifacts.apis.io/scrapenest-dev/skills/scrapenest-dev-scrape-url-workflow.md
slug: scrapenest-dev
tags:
- Web Scraping
- SERP
- AI Agents
- Maps Reviews
- Audio Transcripts
- Translation
website: https://scrapenest.dev/
---
