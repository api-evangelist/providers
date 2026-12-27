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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Passalong Agentic Access
  operation_count: 28
  slug: passalong-dev-agentic-access
  summary_line: 28 operations · 16 acting
api_count: 1
apis:
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Board API from Passalong — 1 operation(s) for board.
  name: Passalong Board API
  slug: passalong-dev-board-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Log API from Passalong — 1 operation(s) for log.
  name: Passalong Log API
  slug: passalong-dev-log-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Me API from Passalong — 1 operation(s) for me.
  name: Passalong Me API
  slug: passalong-dev-me-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Projects API from Passalong — 6 operation(s) for projects.
  name: Passalong Projects API
  slug: passalong-dev-projects-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Shots API from Passalong — 1 operation(s) for shots.
  name: Passalong Shots API
  slug: passalong-dev-shots-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Take API from Passalong — 1 operation(s) for take.
  name: Passalong Take API
  slug: passalong-dev-take-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Tasks API from Passalong — 2 operation(s) for tasks.
  name: Passalong Tasks API
  slug: passalong-dev-tasks-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Uploads API from Passalong — 2 operation(s) for uploads.
  name: Passalong Uploads API
  slug: passalong-dev-uploads-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The W API from Passalong — 1 operation(s) for w.
  name: Passalong W API
  slug: passalong-dev-w-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Work API from Passalong — 8 operation(s) for work.
  name: Passalong Work API
  slug: passalong-dev-work-api
- baseURL: https://passalong.dev
  baseurl_source: declared
  description: The Working API from Passalong — 1 operation(s) for working.
  name: Passalong Working API
  slug: passalong-dev-working-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/passalong-dev/capabilities/passalong-dev-capability-edges.yml
  title: Passalong Business Capability Map
  type: CapabilityMap
  url: capabilities/passalong-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/passalong-dev/agentic-access/passalong-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/passalong-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/passalong-dev/rules/passalong-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/passalong-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/passalong-dev/json-ld/passalong-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/passalong-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/passalong-dev/vocabulary/passalong-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/passalong-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/passalong-dev/data-model/passalong-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/passalong-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/passalong-dev/cli/passalong-dev-cli.yml
  title: ''
  type: CLI
  url: cli/passalong-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/passalong-dev/errors/passalong-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/passalong-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/passalong-dev/conformance/passalong-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/passalong-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/passalong-dev/llms/passalong-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passalong-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/passalong-dev/well-known/passalong-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/passalong-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/passalong-dev/hosts/passalong-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/passalong-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/passalong-dev/vendors/passalong-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/passalong-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/passalong-dev/authentication/passalong-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/passalong-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/passalong-dev/security/passalong-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passalong-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://passalong.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://passalong.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://passalong.dev/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://passalong.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://passalong.dev/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codellyson/passalong
- group: commercial
  title: ''
  type: Pricing
  url: https://passalong.dev/hub/settings/plan
- group: commercial
  title: ''
  type: TermsOfService
  url: https://passalong.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://passalong.dev/privacy
created: '2026-11-20'
description: Passalong provides a platform that lets teams manage AI‑agent‑driven work. It aggregates bug reports, emails, alerts and other tasks into a single hub where agents can act, proof their actions, and export everything as markdown. Users can connect large language models like Claude, ChatGPT, Gemini, or custom tools, and run multiple agents in parallel. The service offers a lightweight CLI, web UI, and integrations with existing issue trackers, aiming to reduce friction and avoid lock‑in by keeping work in plain markdown files.
image: https://passalong.dev/og.png
json_schemas:
- name: Next
  property_count: 2
  slug: passalong-dev-next
- name: Task
  property_count: 7
  slug: passalong-dev-task
- name: Work
  property_count: 24
  slug: passalong-dev-work
jsonld:
- class_count: 3
  name: Passalong Dev Context
  property_count: 29
  slug: passalong-dev-context
layout: provider
modified: '2026-11-20'
name: Passalong
nav: Providers
network: true
overview: 'Passalong publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Board API, Log API, Me API, and 8 more. Tagged areas include Artificial Intelligence, Collaboration, Productivity, Agents, and Platform.


  The Passalong catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Passalong''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, pricing, and 17 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Passalong API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: passalong-dev-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 42.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.64
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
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
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Passalong Authentication
  slug: passalong-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Passalong Domain Security
  slug: passalong-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: passalong-dev
tags:
- Artificial Intelligence
- Collaboration
- Productivity
- Agents
- Platform
website: https://passalong.dev/
---
