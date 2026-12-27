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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.lexq.io
  baseurl_source: declared
  description: 'LexQ API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LexQ API
  slug: lexq-io-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/lexq-io/rules/lexq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lexq-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lexq-io/json-ld/lexq-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lexq-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lexq-io/vocabulary/lexq-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lexq-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lexq-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lexq-io/data-model/lexq-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lexq-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/lexq-io/cli/lexq-io-cli.yml
  title: ''
  type: CLI
  url: cli/lexq-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/lexq-io/changelog/lexq-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lexq-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/lexq-io/security/lexq-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lexq-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lexq-io/authentication/lexq-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lexq-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/lexq-io/errors/lexq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lexq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lexq-io/conformance/lexq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lexq-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lexq-io/llms/lexq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexq-io-llms.txt
- group: other
  href: https://artifacts.apis.io/lexq-io/a2a/lexq-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lexq-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/lexq-io/well-known/lexq-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexq-io-security.txt
- group: agent
  href: https://artifacts.apis.io/lexq-io/well-known/lexq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexq-io/hosts/lexq-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexq-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lexq-io/vendors/lexq-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lexq-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://lexq.io/en/topics/trust
- group: start
  title: ''
  type: Sandbox
  url: https://lexq.io/en/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lexq.io/changelog
- group: auth
  href: https://artifacts.apis.io/lexq-io/security/lexq-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lexq-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lexq-io/security/lexq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lexq.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lexq.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lexq.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lexq.io/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.lexq.io/help/support
- group: company
  title: ''
  type: Blog
  url: https://lexq.io/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lexq.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lexq.io/en/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.lexq.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.lexq.io/.well-known/skills/index.json
created: '2026-11-15'
description: LexQ is a Decision Operations Platform for engineering teams, enabling them to define, simulate, and deploy business rules without touching application code. The service offers rule testing on real production traffic, impact simulation, decision replay, and full traceability, helping teams ship changes confidently.
image: https://lexq.io/og-image.png
json_schemas:
- name: GetApiV1ExecutionGroupsGroupidRequirementsResponse
  property_count: 5
  slug: lexq-io-get-api-v1-execution-groups-groupid-requirements-response
- name: GetApiV1PartnersProvenanceTraceidResponse
  property_count: 4
  slug: lexq-io-get-api-v1-partners-provenance-traceid-response
- name: PostApiV1ExecutionCompositeRequest
  property_count: 3
  slug: lexq-io-post-api-v1-execution-composite-request
- name: PostApiV1ExecutionGroupsGroupidBatchRequest
  property_count: 2
  slug: lexq-io-post-api-v1-execution-groups-groupid-batch-request
- name: PostApiV1PartnersAnalyticsDryRunCompareResponse
  property_count: 8
  slug: lexq-io-post-api-v1-partners-analytics-dry-run-compare-response
- name: PostApiV1PartnersReplayDecisionsResponse
  property_count: 2
  slug: lexq-io-post-api-v1-partners-replay-decisions-response
jsonld:
- class_count: 12
  name: Lexq Io Context
  property_count: 32
  slug: lexq-io-context
layout: provider
modified: '2026-11-15'
name: LexQ
nav: Providers
network: true
overview: 'LexQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Decision Operations, Rule Engine, Business Rules, Audit Trail, and Impact Simulation.


  The LexQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LexQ''s developer surface includes CLI, changelog, authentication, sandbox, documentation, API reference, getting-started guide, and 25 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: LexQ API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: lexq-io-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 39.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.74
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 69.1
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexq-io/lexq-io-2026-12-08T224523.png
security:
- kind: authentication
  name: LexQ Authentication
  slug: lexq-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LexQ Domain Security
  slug: lexq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LexQ Vulnerability Disclosure
  slug: lexq-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lexq-io
tags:
- Decision Operations
- Rule Engine
- Business Rules
- Audit Trail
- Impact Simulation
website: https://lexq.io/
---
