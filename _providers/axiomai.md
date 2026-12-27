---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 18.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Axiom.ai's developer hub covering Chrome API, Step API, and Orchestrate API.
  name: Axiom AI API
  slug: axiom-ai-api
- baseURL: https://lar.axiom.ai
  baseurl_source: declared
  description: Axiom.ai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Axiom.ai API
  slug: axiomai-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/axiomai/rate-limits/axiomai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axiomai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/axiomai/plans/axiomai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axiomai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/axiomai/rules/axiomai-rules.yml
  title: ''
  type: Spectral
  url: rules/axiomai-rules.yml
- group: design
  href: https://artifacts.apis.io/axiomai/json-ld/axiomai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axiomai-context.jsonld
- group: design
  href: https://artifacts.apis.io/axiomai/vocabulary/axiomai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axiomai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/axiomai/data-model/axiomai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axiomai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/axiomai/changelog/axiomai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/axiomai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/axiomai/authentication/axiomai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axiomai-authentication.yml
- group: design
  href: https://artifacts.apis.io/axiomai/conformance/axiomai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axiomai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/axiomai/llms/axiomai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axiomai-llms.txt
- group: other
  href: https://artifacts.apis.io/axiomai/hosts/axiomai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axiomai-hosts.yml
- group: other
  href: https://artifacts.apis.io/axiomai/vendors/axiomai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axiomai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://axiom.ai/video-guides/webhooks/make/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axiom.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axiom.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://axiom.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://axiom.ai/scrape/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://axiom.ai/docs/no-code-tool/release-notes
- group: company
  title: ''
  type: Blog
  url: https://axiom.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://axiom.ai/docs/no-code-tool/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://axiom.ai/docs/developer-hub/api/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.axiom.ai/
- group: auth
  href: https://artifacts.apis.io/axiomai/security/axiomai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axiomai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axiom.ai
coverage:
  checked: '2026-12-10'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are published.
  evidence:
  - status: 200
    url: https://axiom.ai/docs/developer-hub/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Axiom.ai provides a no‑code platform for building browser bots that automate website actions, data extraction and repetitive tasks. Users can create web‑scraping workflows and automation scripts without writing code, leveraging AI‑assisted tools to interact with any web app. The service emphasizes quick setup, visual editing, and integration with existing workflows, targeting developers, marketers and businesses seeking to streamline online processes.
image: https://axiom.ai/social/default.png
json_schemas:
- name: PostApiV3RemainingRuntimeRequest
  property_count: 1
  slug: axiomai-post-api-v3-remaining-runtime-request
- name: PostApiV3RunDataRequest
  property_count: 2
  slug: axiomai-post-api-v3-run-data-request
- name: PostApiV3RunDataResponse
  property_count: 3
  slug: axiomai-post-api-v3-run-data-response
- name: PostApiV3StopRequest
  property_count: 2
  slug: axiomai-post-api-v3-stop-request
- name: PostApiV5BrowserCloseRequest
  property_count: 1
  slug: axiomai-post-api-v5-browser-close-request
- name: PostApiV5DesktopTriggerRequest
  property_count: 2
  slug: axiomai-post-api-v5-desktop-trigger-request
jsonld:
- class_count: 8
  name: Axiomai Context
  property_count: 10
  slug: axiomai-context
layout: provider
modified: '2026-12-10'
name: Axiom.ai
nav: Providers
network: true
overview: 'Axiom.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, No-Code, Web Scraping, and Artificial Intelligence.


  The Axiom.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Axiom.ai''s developer surface includes changelog, authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Axiom.ai Plans Pricing
  plan_count: 4
  slug: axiomai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Axiom.ai Rate Limits
  slug: axiomai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Axiom.ai API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: axiomai-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 41.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.1
  coverage:
    artifact_dirs: 22
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.2
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 40.5
  previous_composite: 42.1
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Axiom.ai Authentication
  slug: axiomai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Axiom.ai Domain Security
  slug: axiomai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: axiomai
tags:
- Company
- Automation
- No-Code
- Web Scraping
- Artificial Intelligence
website: https://axiom.ai
---
