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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Promptster Agentic Access
  operation_count: 4
  slug: promptster-dev-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.promptster.dev/v1
  baseurl_source: declared
  description: Test and compare AI prompts
  name: Promptster Prompts API
  slug: promptster-dev-prompts-api
- baseURL: https://www.promptster.dev/v1
  baseurl_source: declared
  description: Usage statistics and history
  name: Promptster Usage API
  slug: promptster-dev-usage-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/promptster-dev/agentic-access/promptster-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/promptster-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/promptster-dev/rules/promptster-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/promptster-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/promptster-dev/json-ld/promptster-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/promptster-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/promptster-dev/vocabulary/promptster-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promptster-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/promptster-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/promptster-dev/data-model/promptster-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/promptster-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/promptster-dev/changelog/promptster-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/promptster-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/promptster-dev/errors/promptster-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/promptster-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/promptster-dev/conformance/promptster-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptster-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promptster-dev/llms/promptster-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptster-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/promptster-dev/well-known/promptster-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptster-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptster-dev/hosts/promptster-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptster-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptster-dev/vendors/promptster-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptster-dev-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.promptster.dev/docs/api/quickstart
- group: auth
  href: https://artifacts.apis.io/promptster-dev/authentication/promptster-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptster-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/promptster-dev/security/promptster-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptster-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promptster.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.promptster.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.promptster.dev/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptster.dev/#pricing
- group: company
  title: ''
  type: Blog
  url: https://www.promptster.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promptster.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promptster.dev/terms
created: '2026-11-21'
description: Promptster is an AI testing and production monitoring platform that lets developers compare AI models across multiple providers side‑by‑side. It offers a public REST API and an MCP server for integration with AI coding assistants like Claude, Cursor, and Windsurf. Users can monitor prompt quality, response speed, and cost, with tiered pricing from a free tier (2,000 calls/month) up to a $29/month scale plan offering 25,000 calls/month and priority support. The service includes data export, alerting, and a dashboard for tracking model performance over time.
image: https://www.promptster.dev/og-image.png
json_schemas:
- name: ComparePromptsRequest
  property_count: 6
  slug: promptster-dev-compare-prompts-request
- name: ComparePromptsResponse
  property_count: 4
  slug: promptster-dev-compare-prompts-response
- name: HistoryResponse
  property_count: 3
  slug: promptster-dev-history-response
- name: TestPromptRequest
  property_count: 8
  slug: promptster-dev-test-prompt-request
- name: TestPromptResponse
  property_count: 9
  slug: promptster-dev-test-prompt-response
- name: UsageResponse
  property_count: 4
  slug: promptster-dev-usage-response
jsonld:
- class_count: 16
  name: Promptster Dev Context
  property_count: 41
  slug: promptster-dev-context
layout: provider
modified: '2026-11-21'
name: Promptster
nav: Providers
network: true
overview: 'Promptster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Prompts API and Usage API. Tagged areas include Artificial Intelligence, Monitoring, Testing, and MCP.


  The Promptster catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Promptster''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, pricing, engineering blog, and 16 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Promptster API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: promptster-dev-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.3
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 24.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Promptster Authentication
  slug: promptster-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Promptster Domain Security
  slug: promptster-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: test-prompt
  slug: promptster-dev-test-prompt
  url: https://artifacts.apis.io/promptster-dev/skills/promptster-dev-test-prompt.md
slug: promptster-dev
tags:
- Artificial Intelligence
- Monitoring
- Testing
- MCP
website: https://www.promptster.dev/
---
