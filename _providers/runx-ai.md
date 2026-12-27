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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.runx.ai
  baseurl_source: declared
  description: 'runx API as documented publicly: 33 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: runx API
  slug: runx-ai-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/runx-ai/rules/runx-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/runx-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/runx-ai/json-ld/runx-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runx-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/runx-ai/vocabulary/runx-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runx-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runx-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runx-ai/data-model/runx-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runx-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/runx-ai/cli/runx-ai-cli.yml
  title: ''
  type: CLI
  url: cli/runx-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/runx-ai/conventions/runx-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/runx-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/runx-ai/conventions/runx-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runx-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/runx-ai/conformance/runx-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runx-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runx-ai/llms/runx-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runx-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/runx-ai/mcp/runx-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/runx-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/runx-ai/hosts/runx-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runx-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/runx-ai/vendors/runx-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runx-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runx.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://runx.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://runx.ai/status
- group: auth
  title: ''
  type: Security
  url: https://runx.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runx.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://runx.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://runx.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://runx.ai/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.runx.test/v1/runs/run-101
- group: docs
  title: ''
  type: APIReference
  url: https://runx.ai/docs/api
- group: auth
  href: https://artifacts.apis.io/runx-ai/security/runx-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runx-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runx-ai/security/runx-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runx-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runx.ai/
created: '2026-11-24'
description: Runx provides a platform that lets you run the whole operation by leveraging AI agents with specialist skills to automate product launches, growth, research, and development workflows. It offers integrations, connectors, and documentation to help teams coordinate releases, marketing, and internal processes efficiently.
image: https://runx.ai/og/default.png
json_schemas:
- name: GetV1ConnectorsNamespaceVersionsVersionPackageResponse
  property_count: 5
  slug: runx-ai-get-v1-connectors-namespace-versions-version-package-response
- name: GetV1FeedResponse
  property_count: 3
  slug: runx-ai-get-v1-feed-response
- name: GetV1ProjectionsReceiptsResponse
  property_count: 4
  slug: runx-ai-get-v1-projections-receipts-response
- name: GetV1PublishersSlugResponse
  property_count: 2
  slug: runx-ai-get-v1-publishers-slug-response
- name: GetV1SkillsResponse
  property_count: 14
  slug: runx-ai-get-v1-skills-response
- name: GetV1TrustKeysResponse
  property_count: 2
  slug: runx-ai-get-v1-trust-keys-response
jsonld:
- class_count: 31
  name: Runx Ai Context
  property_count: 61
  slug: runx-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.runx.ai.
  name: runx MCP Server
  slug: runx-ai-mcp-yml
modified: '2026-11-24'
name: runx
nav: Providers
network: true
overview: 'runx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Platform, and Integration.


  The runx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  runx''s developer surface includes CLI, support, documentation, changelog, getting-started guide, API reference, and 20 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: runx API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: runx-ai-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 36.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: runx Domain Security
  slug: runx-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: runx Vulnerability Disclosure
  slug: runx-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: runx-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Platform
- Integration
website: https://runx.ai/
---
