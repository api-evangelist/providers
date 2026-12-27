---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    idempotency: documented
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
    pagination_ratio: false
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Experimental public API for projects, coding-agent sessions, extensions, files, events, and terminals on a Codevisor server.
  name: Codevisor Server API
  slug: codevisor-server-api
- description: Codevisor API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Codevisor API
  slug: codevisor-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/codevisor/rules/codevisor-rules.yml
  title: ''
  type: Spectral
  url: rules/codevisor-rules.yml
- group: design
  href: https://artifacts.apis.io/codevisor/json-ld/codevisor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codevisor-context.jsonld
- group: design
  href: https://artifacts.apis.io/codevisor/vocabulary/codevisor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codevisor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/codevisor/data-model/codevisor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codevisor-data-model.yml
- group: design
  href: https://artifacts.apis.io/codevisor/conventions/codevisor-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/codevisor-conventions.yml
- group: design
  href: https://artifacts.apis.io/codevisor/conventions/codevisor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codevisor-conventions.yml
- group: auth
  href: https://artifacts.apis.io/codevisor/authentication/codevisor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codevisor-authentication.yml
- group: design
  href: https://artifacts.apis.io/codevisor/conformance/codevisor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codevisor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codevisor/llms/codevisor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codevisor-llms.txt
- group: agent
  href: https://artifacts.apis.io/codevisor/well-known/codevisor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codevisor-well-known.yml
- group: other
  href: https://artifacts.apis.io/codevisor/hosts/codevisor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codevisor-hosts.yml
- group: other
  href: https://artifacts.apis.io/codevisor/vendors/codevisor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codevisor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/codevisor/security/codevisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codevisor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codevisor.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.codevisor.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.codevisor.dev/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.codevisor.dev/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.codevisor.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codevisor.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.codevisor.dev/terms
coverage:
  checked: '2026-12-18'
  detail: OpenAPI document not available; GET https://api.codevisor.dev/openapi.json returned 404 and docs only reference a localhost URL.
  evidence:
  - status: 404
    url: https://api.codevisor.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Codevisor provides a platform that runs a crew of coding agents, enabling developers to execute multiple AI models such as Claude, CodeX, Pi, and over 30 others simultaneously. The service offers native macOS, iOS, and Linux applications, a server for x86-64 and arm64, and integrates with tools like Gmail via plugins. Features include automatic token rotation, context window management, usage limits, and cross‑device synchronization. Codevisor aims to simplify AI‑assisted development workflows for individuals and teams, delivering a unified environment for coding agents across desktops and mobile devices.
image: https://www.codevisor.dev/screenshots/og.png
json_schemas:
- name: GetV1BotsResponse
  property_count: 7
  slug: codevisor-get-v1-bots-response
- name: GetV1HealthResponse
  property_count: 11
  slug: codevisor-get-v1-health-response
- name: GetV1InfoResponse
  property_count: 12
  slug: codevisor-get-v1-info-response
- name: GetV1McpsResponse
  property_count: 23
  slug: codevisor-get-v1-mcps-response
- name: PostV1BotsRequest
  property_count: 7
  slug: codevisor-post-v1-bots-request
- name: PostV1BotsResponse
  property_count: 17
  slug: codevisor-post-v1-bots-response
jsonld:
- class_count: 11
  name: Codevisor Context
  property_count: 69
  slug: codevisor-context
layout: provider
modified: '2026-12-14'
name: Codevisor
nav: Providers
network: true
overview: 'Codevisor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Coding, Platform, Developer Tools, and Automation.


  The Codevisor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Codevisor''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Codevisor API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: codevisor-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 28.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.65
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 28.7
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
  name: Codevisor Authentication
  slug: codevisor-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Codevisor Domain Security
  slug: codevisor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: codevisor
tags:
- Artificial Intelligence
- Coding
- Platform
- Developer Tools
- Automation
website: https://www.codevisor.dev
---
