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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API endpoints for AI agents as documented in the Wheel of Heaven Docs.
  name: Wheel of Heaven API
  slug: wheel-of-heaven-api
- baseURL: https://api.wheelofheaven.world
  baseurl_source: declared
  description: Wheel of Heaven API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Wheel of Heaven API
  slug: wheelofheaven-world-api
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/wheelofheaven-world/well-known/wheelofheaven-world-wheelofheaven-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wheelofheaven-world-wheelofheaven-security.txt
- group: design
  href: https://artifacts.apis.io/wheelofheaven-world/rules/wheelofheaven-world-rules.yml
  title: ''
  type: Spectral
  url: rules/wheelofheaven-world-rules.yml
- group: design
  href: https://artifacts.apis.io/wheelofheaven-world/json-ld/wheelofheaven-world-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wheelofheaven-world-context.jsonld
- group: design
  href: https://artifacts.apis.io/wheelofheaven-world/vocabulary/wheelofheaven-world-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wheelofheaven-world-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wheelofheaven-world/data-model/wheelofheaven-world-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wheelofheaven-world-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wheelofheaven-world/changelog/wheelofheaven-world-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wheelofheaven-world-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/wheelofheaven/.github/blob/main/SECURITY.md
- group: operate
  href: https://artifacts.apis.io/wheelofheaven-world/lifecycle/wheelofheaven-world-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/wheelofheaven-world-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wheelofheaven-world/lifecycle/wheelofheaven-world-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wheelofheaven-world-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wheelofheaven-world/conformance/wheelofheaven-world-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wheelofheaven-world-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wheelofheaven-world/llms/wheelofheaven-world-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wheelofheaven-world-llms.txt
- group: auth
  href: https://artifacts.apis.io/wheelofheaven-world/well-known/wheelofheaven-world-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wheelofheaven-world-www-security.txt
- group: auth
  href: https://artifacts.apis.io/wheelofheaven-world/well-known/wheelofheaven-world-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wheelofheaven-world-security.txt
- group: agent
  href: https://artifacts.apis.io/wheelofheaven-world/well-known/wheelofheaven-world-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wheelofheaven-world-well-known.yml
- group: other
  href: https://artifacts.apis.io/wheelofheaven-world/hosts/wheelofheaven-world-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wheelofheaven-world-hosts.yml
- group: other
  href: https://artifacts.apis.io/wheelofheaven-world/vendors/wheelofheaven-world-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wheelofheaven-world-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.wheelofheaven.world/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wheelofheaven/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wheelofheaven.world/ai-ingestion/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wheelofheaven.world/
- group: auth
  href: https://artifacts.apis.io/wheelofheaven-world/security/wheelofheaven-world-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wheelofheaven-world-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wheelofheaven-world/security/wheelofheaven-world-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wheelofheaven-world-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wheelofheaven.world/
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://docs.wheelofheaven.world/ai-ingestion/api-for-ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Wheel of Heaven is an open, community‑driven platform that aggregates mythological, historical, and astronomical knowledge into a searchable, free‑to‑use web resource. The site offers a wiki‑style encyclopedia, timelines, maps, and datasets covering ages, constellations, and cultural narratives. Content is released to the public domain under CC0, with multilingual support and open‑source code, encouraging contributions and scholarly use.
image: https://assets.wheelofheaven.world/images/og/en/default/index.jpg
json_schemas:
- name: GetV1ContextResponse
  property_count: 1
  slug: wheelofheaven-world-get-v1-context-response
- name: GetV1ContextSourcesResponse
  property_count: 1
  slug: wheelofheaven-world-get-v1-context-sources-response
- name: GetV1ContextTerminologyResponse
  property_count: 1
  slug: wheelofheaven-world-get-v1-context-terminology-response
- name: GetV1DeWikiElohimResponse
  property_count: 3
  slug: wheelofheaven-world-get-v1-de-wiki-elohim-response
- name: GetV1SearchTheResponse
  property_count: 1
  slug: wheelofheaven-world-get-v1-search-the-response
- name: GetV1TranslationsSlugSourceResponse
  property_count: 1
  slug: wheelofheaven-world-get-v1-translations-slug-source-response
jsonld:
- class_count: 12
  name: Wheelofheaven World Context
  property_count: 9
  slug: wheelofheaven-world-context
layout: provider
modified: '2026-11-28'
name: Wheel of Heaven
nav: Providers
network: true
overview: 'Wheel of Heaven is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge, Open Source, Community, Mythology, and Astronomy.


  The Wheel of Heaven catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wheel of Heaven''s developer surface includes changelog, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Wheel of Heaven API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: wheelofheaven-world-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 26.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 27.2
    developer_ergonomics: 20.9
    discoverability: 85.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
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
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wheel of Heaven Domain Security
  slug: wheelofheaven-world-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Wheel of Heaven Vulnerability Disclosure
  slug: wheelofheaven-world-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wheelofheaven-world
tags:
- Knowledge
- Open Source
- Community
- Mythology
- Astronomy
website: https://wheelofheaven.world/
---
