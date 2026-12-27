---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Forkmate provides AI‑powered calorie and macro tracking APIs. The developer portal at https://forkmate.ai/connect/developers/ describes the API but no machine‑readable contract is published.
  name: Forkmate API
  slug: forkmate-api
- baseURL: https://mcp.forkmate.ai
  baseurl_source: declared
  description: 'Forkmate API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Forkmate API
  slug: forkmate-ai-api
artifact_total: 8
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://forkmate.ai/connect
- group: design
  href: https://artifacts.apis.io/forkmate-ai/rules/forkmate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/forkmate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/forkmate-ai/json-ld/forkmate-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forkmate-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/forkmate-ai/vocabulary/forkmate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forkmate-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forkmate-ai/data-model/forkmate-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forkmate-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/forkmate-ai/changelog/forkmate-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/forkmate-ai-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://forkmate.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/forkmate-ai/authentication/forkmate-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forkmate-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/forkmate-ai/conformance/forkmate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forkmate-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forkmate-ai/llms/forkmate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forkmate-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/forkmate-ai/well-known/forkmate-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/forkmate-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/forkmate-ai/well-known/forkmate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forkmate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/forkmate-ai/hosts/forkmate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forkmate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/forkmate-ai/vendors/forkmate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forkmate-ai-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://forkmate.ai/roadmap/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://forkmate.ai/connect/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://forkmate.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/forkmate-ai/security/forkmate-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forkmate-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forkmate-ai/security/forkmate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forkmate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forkmate.ai/
- group: company
  title: ''
  type: Blog
  url: https://forkmate.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forkmate.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forkmate.ai/privacy/
coverage:
  checked: '2026-11-08'
  detail: Developer portal is public but no OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://forkmate.ai/connect/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Forkmate is a free AI‑powered calorie and macro tracker. Users can log meals by typing or speaking to AI assistants like Claude, ChatGPT, or Cursor. The service offers no‑card, ad‑free usage, imports from MyFitnessPal, photo‑based logging, and data export.
image: https://forkmate.ai/og.png
json_schemas:
- name: PostRequest
  property_count: 3
  slug: forkmate-ai-post-request
jsonld:
- class_count: 1
  name: Forkmate Ai Context
  property_count: 3
  slug: forkmate-ai-context
layout: provider
modified: '2026-11-08'
name: Forkmate
nav: Providers
network: true
overview: 'Forkmate is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Nutrition, Artificial Intelligence, Free, and Calorie Tracker.


  The Forkmate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Forkmate''s developer surface includes getting-started guide, changelog, authentication, engineering blog, and 19 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Forkmate API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: forkmate-ai-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 12.1
      score: 22.7
      weight: 0.15
    base: 29.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forkmate-ai/forkmate-ai-2026-12-08T210445.png
security:
- kind: authentication
  name: Forkmate Authentication
  slug: forkmate-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Forkmate Domain Security
  slug: forkmate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Forkmate Vulnerability Disclosure
  slug: forkmate-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: forkmate-ai
tags:
- Health
- Nutrition
- Artificial Intelligence
- Free
- Calorie Tracker
website: https://forkmate.ai/
---
