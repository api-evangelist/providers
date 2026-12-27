---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP API reference for the Homespun relay serving endpoints under /v1.
  name: Homespun API
  slug: homespun-api
- description: 'Homespun API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Homespun API
  slug: homespun-dev-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/homespun-dev/vendors/homespun-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homespun-dev-vendors.yml
- group: design
  href: https://artifacts.apis.io/homespun-dev/rules/homespun-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/homespun-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/homespun-dev/json-ld/homespun-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/homespun-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/homespun-dev/vocabulary/homespun-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/homespun-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/homespun-dev/data-model/homespun-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/homespun-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/homespun-dev/conformance/homespun-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homespun-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/homespun-dev/llms/homespun-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homespun-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/homespun-dev/well-known/homespun-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homespun-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/homespun-dev/well-known/homespun-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/homespun-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/homespun-dev/hosts/homespun-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homespun-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homespun.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://homespun.dev/support
- group: auth
  title: ''
  type: Security
  url: https://homespun.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homespun.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://homespun.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.homespun.dev/agents/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.homespun.dev/
- group: auth
  href: https://artifacts.apis.io/homespun-dev/security/homespun-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/homespun-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homespun-dev/security/homespun-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homespun-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homespun.dev/
coverage:
  checked: '2026-11-11'
  detail: Docs are public but no OpenAPI/AsyncAPI/GraphQL spec could be found despite probing common spec URLs and the API reference page.
  evidence:
  - status: 0
    url: https://api.homespun.dev/openapi.json
  - status: 0
    url: https://api.homespun.dev/openapi.yaml
  - status: 0
    url: https://api.homespun.dev/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Homespun enables users to generate real web applications instantly from AI prompts, offering a no‑code platform where each app gets its own URL, sign‑in, and database. Built to work with Claude and other LLMs, it abstracts hosting, domain management and backend setup, delivering functional apps in about ten minutes. The service targets developers, startups, and teams seeking rapid prototyping without infrastructure overhead.
image: https://homespun.dev/og-card.png
json_schemas:
- name: GetHsTasksResponse
  property_count: 1
  slug: homespun-dev-get-hs-tasks-response
- name: GetV1AppsIdCollectionsNameResponse
  property_count: 3
  slug: homespun-dev-get-v1-apps-id-collections-name-response
- name: PatchV1AppsIdCollectionsNameKeyRequest
  property_count: 3
  slug: homespun-dev-patch-v1-apps-id-collections-name-key-request
- name: PatchV1AppsIdCollectionsNameKeyResponse
  property_count: 1
  slug: homespun-dev-patch-v1-apps-id-collections-name-key-response
jsonld:
- class_count: 4
  name: Homespun Dev Context
  property_count: 7
  slug: homespun-dev-context
layout: provider
modified: '2026-11-11'
name: Homespun
nav: Providers
network: true
overview: 'Homespun is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include No-Code, Artificial Intelligence, Rapid Prototyping, Web App, and Platform.


  The Homespun catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Homespun''s developer surface includes support, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Homespun API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: homespun-dev-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 27.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.37
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homespun-dev/homespun-dev-2026-12-08T214918.png
security:
- kind: domain-security
  name: Homespun Domain Security
  slug: homespun-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Homespun Vulnerability Disclosure
  slug: homespun-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: homespun-dev
tags:
- No-Code
- Artificial Intelligence
- Rapid Prototyping
- Web App
- Platform
- Company
website: https://homespun.dev/
---
