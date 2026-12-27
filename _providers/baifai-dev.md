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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for the BAIFAI platform providing language, compiler, runtime and library access as documented.
  name: BAIFAI API
  slug: baifai-api
- baseURL: https://adamant.baifai.dev
  baseurl_source: declared
  description: Adamant OS API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Adamant OS API
  slug: baifai-dev-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/baifai-dev/rules/baifai-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/baifai-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/baifai-dev/json-ld/baifai-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/baifai-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/baifai-dev/vocabulary/baifai-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/baifai-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/baifai-dev/data-model/baifai-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/baifai-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/baifai-dev/changelog/baifai-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/baifai-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/baifai-dev/conformance/baifai-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/baifai-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/baifai-dev/llms/baifai-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baifai-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/baifai-dev/hosts/baifai-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/baifai-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/baifai-dev/security/baifai-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baifai-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baifai.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://baifai.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://baifai.dev/start/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baifai.dev/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tommac/baifai
coverage:
  checked: '2026-12-25'
  detail: Documentation pages are publicly accessible but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 6
    url: https://api.baifai.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: BAIFAI is a typed programming language and toolchain designed for building, verifying, and sharing AI agent programs. The platform provides a language, compiler, runtime, and libraries that enable developers to create robust, secure AI agents, with features such as versioned documentation, example projects, a code library, and integration with research and benchmarking tools. BAIFAI aims to simplify AI development by offering a cohesive ecosystem for agents, benchmarks, and provable correctness.
image: https://baifai.dev/og-card.png
json_schemas:
- name: PostAcpRequest
  property_count: 9
  slug: baifai-dev-post-acp-request
- name: PostAcpResponse
  property_count: 6
  slug: baifai-dev-post-acp-response
jsonld:
- class_count: 2
  name: Baifai Dev Context
  property_count: 14
  slug: baifai-dev-context
layout: provider
modified: '2026-12-24'
name: Adamant OS
nav: Providers
network: true
overview: 'Adamant OS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Programming Language, Toolchain, and Agents.


  The Adamant OS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Adamant OS''s developer surface includes changelog, documentation, getting-started guide, and 11 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Adamant OS API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: baifai-dev-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 23.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 19.0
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
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Adamant OS Domain Security
  slug: baifai-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baifai-dev
tags:
- Company
- Artificial Intelligence
- Programming Language
- Toolchain
- Agents
website: https://baifai.dev/
---
