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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Joocy interactive presentation API documented at the developer portal.
  name: Joocy API
  slug: joocy
- description: 'Joocy API as documented publicly: 30 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Joocy API
  slug: joo-cy-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/joo-cy/rules/joo-cy-rules.yml
  title: ''
  type: Spectral
  url: rules/joo-cy-rules.yml
- group: design
  href: https://artifacts.apis.io/joo-cy/json-ld/joo-cy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/joo-cy-context.jsonld
- group: design
  href: https://artifacts.apis.io/joo-cy/vocabulary/joo-cy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/joo-cy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/joo-cy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/joo-cy/data-model/joo-cy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/joo-cy-data-model.yml
- group: build
  href: https://artifacts.apis.io/joo-cy/cli/joo-cy-cli.yml
  title: ''
  type: CLI
  url: cli/joo-cy-cli.yml
- group: design
  href: https://artifacts.apis.io/joo-cy/conformance/joo-cy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joo-cy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/joo-cy/llms/joo-cy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joo-cy-llms.txt
- group: other
  href: https://artifacts.apis.io/joo-cy/hosts/joo-cy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joo-cy-hosts.yml
- group: other
  href: https://artifacts.apis.io/joo-cy/vendors/joo-cy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joo-cy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/joo-cy/security/joo-cy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joo-cy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joo.cy/
- group: docs
  title: ''
  type: Documentation
  url: https://joo.cy/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://joo.cy/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://joo.cy/docs/agents/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joo.cy/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joo.cy/terms/
coverage:
  checked: '2026-11-13'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://joo.cy/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Joocy provides an interactive presentation platform that enables live polls, quizzes, word clouds, and Q&A directly within slide decks. Users can upload or create decks in PDF, PowerPoint, Keynote, or Google Slides, then add real‑time audience interaction without requiring an app or sign‑up. The service stores minimal data, offers AI‑assisted deck creation, and supports up to 2,000 participants per session, focusing on privacy and ease of use.
image: https://joo.cy/brand/share.jpg
json_schemas:
- name: GetApiV1DecksIdResponse
  property_count: 4
  slug: joo-cy-get-api-v1-decks-id-response
- name: PatchDecksIdRequest
  property_count: 1
  slug: joo-cy-patch-decks-id-request
- name: PostDecksIdSourcesSourceidApplyRequest
  property_count: 2
  slug: joo-cy-post-decks-id-sources-sourceid-apply-request
- name: PostSessionsSidControlRequest
  property_count: 6
  slug: joo-cy-post-sessions-sid-control-request
- name: PutDecksIdMetaRequest
  property_count: 2
  slug: joo-cy-put-decks-id-meta-request
- name: PutDecksIdRequest
  property_count: 2
  slug: joo-cy-put-decks-id-request
jsonld:
- class_count: 30
  name: Joo Cy Context
  property_count: 25
  slug: joo-cy-context
layout: provider
modified: '2026-11-13'
name: Joocy
nav: Providers
network: true
overview: 'Joocy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Interactive, Presentation, Live Polling, Audience Engagement, and Artificial Intelligence.


  The Joocy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Joocy''s developer surface includes CLI, documentation, API reference, getting-started guide, and 13 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Joocy API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: joo-cy-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 27.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 43.5
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 27.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joo-cy/joo-cy-2026-12-08T222000.png
security:
- kind: domain-security
  name: Joocy Domain Security
  slug: joo-cy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joo-cy
tags:
- Interactive
- Presentation
- Live Polling
- Audience Engagement
- Artificial Intelligence
website: https://joo.cy/
---
