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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: SaveHQ Agentic Access
  operation_count: 58
  slug: savehq-app-agentic-access
  summary_line: 58 operations · 48 acting
api_count: 1
apis:
- baseURL: https://savehq.app
  baseurl_source: declared
  description: The same actions as SaveHQ's own AI and the MCP tools.
  name: SaveHQ Change the board API
  slug: savehq-app-change-the-board-api
- baseURL: https://savehq.app
  baseurl_source: declared
  description: The Save and read API from SaveHQ — 10 operation(s) for save and read.
  name: SaveHQ Save and read API
  slug: savehq-app-save-and-read-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/savehq-app/agentic-access/savehq-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/savehq-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/savehq-app/rules/savehq-app-rules.yml
  title: ''
  type: Spectral
  url: rules/savehq-app-rules.yml
- group: design
  href: https://artifacts.apis.io/savehq-app/json-ld/savehq-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/savehq-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/savehq-app/vocabulary/savehq-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/savehq-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/savehq-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/savehq-app/data-model/savehq-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/savehq-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/savehq-app/errors/savehq-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/savehq-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/savehq-app/conformance/savehq-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/savehq-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/savehq-app/llms/savehq-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/savehq-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/savehq-app/well-known/savehq-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/savehq-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/savehq-app/hosts/savehq-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/savehq-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/savehq-app/vendors/savehq-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/savehq-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/savehq-app/authentication/savehq-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/savehq-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/savehq-app/security/savehq-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savehq-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://savehq.app/
- group: docs
  title: ''
  type: Documentation
  url: https://savehq.app/integrations
- group: docs
  title: ''
  type: APIReference
  url: https://savehq.app/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://savehq.app/signup
- group: operate
  title: ''
  type: Support
  url: https://savehq.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savehq.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savehq.app/terms
created: '2026-11-23'
description: SaveHQ is a chat‑based bookmarking service that lets users save links, photos, videos and notes via popular messaging platforms such as Instagram, iMessage/SMS, WhatsApp, Telegram and X. Users can also email CSV or Excel files to import@savehq.app. The service organizes saved items into collections that can be shared with friends, and provides an AI‑driven MCP server (https://savehq.app/api/mcp) for programmatic saving, searching and organizing. SaveHQ emphasizes no‑download web access and AI integration with Claude, ChatGPT, Muse and other agents.
image: https://savehq.app/opengraph-image.png?882e5294d8a4ae4b
json_schemas:
- name: ChangeDone
  property_count: 4
  slug: savehq-app-change-done
- name: NeedsConfirmation
  property_count: 5
  slug: savehq-app-needs-confirmation
jsonld:
- class_count: 2
  name: Savehq App Context
  property_count: 7
  slug: savehq-app-context
layout: provider
modified: '2026-11-23'
name: SaveHQ
nav: Providers
network: true
overview: 'SaveHQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Change the board API and Save and read API. Tagged areas include Bookmarking, Artificial Intelligence, Messaging, Collaboration, and No‑download.


  The SaveHQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SaveHQ''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 16 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SaveHQ API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 6
  slug: savehq-app-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.0
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 45.9
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: derived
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
    score: 0.0
security:
- kind: authentication
  name: SaveHQ Authentication
  slug: savehq-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SaveHQ Domain Security
  slug: savehq-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: bookmarking
  slug: savehq-app-bookmarking
  url: https://artifacts.apis.io/savehq-app/skills/savehq-app-bookmarking.md
slug: savehq-app
tags:
- Bookmarking
- Artificial Intelligence
- Messaging
- Collaboration
- No‑download
website: https://savehq.app/
---
