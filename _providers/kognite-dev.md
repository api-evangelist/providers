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
  score: 35.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kognite provides an MCP‑native agent memory platform with a developer API documented at https://kognite.dev/docs.
  name: Kognite API
  slug: api
- baseURL: https://api.kognite.dev
  baseurl_source: declared
  description: 'Kognite API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Kognite API
  slug: kognite-dev-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/kognite-dev/capabilities/kognite-dev-capability-edges.yml
  title: Kognite Business Capability Map
  type: CapabilityMap
  url: capabilities/kognite-dev-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/kognite-dev/rules/kognite-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/kognite-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/kognite-dev/json-ld/kognite-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kognite-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/kognite-dev/vocabulary/kognite-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kognite-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kognite-dev/data-model/kognite-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kognite-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/kognite-dev/cli/kognite-dev-cli.yml
  title: ''
  type: CLI
  url: cli/kognite-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/kognite-dev/authentication/kognite-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kognite-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/kognite-dev/conformance/kognite-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kognite-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kognite-dev/llms/kognite-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kognite-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/kognite-dev/well-known/kognite-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kognite-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/kognite-dev/hosts/kognite-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kognite-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/kognite-dev/vendors/kognite-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kognite-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.kognite.dev/login
- group: other
  title: ''
  type: Leadership
  url: https://app.kognite.dev/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/global-software-development-eu
- group: operate
  title: ''
  type: ChangeLog
  url: https://kognite.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://kognite.dev/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.kognite.dev</code
- group: docs
  title: ''
  type: APIReference
  url: https://kognite.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/kognite-dev/security/kognite-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kognite-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kognite.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://kognite.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://kognite.dev/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kognite.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kognite.dev/privacy
created: '2026-11-13'
description: Kognite provides an MCP‑native agent memory platform that stores and retrieves contextual information for AI agents across tools such as Claude, Cursor, VS Code, and more. Built by Global Software Development SRL in Bucharest, Romania, the service offers free tiers and paid plans starting at $19 /mo, featuring a graph memory layer, hybrid search, and integrations with multiple AI models. The platform aims to simplify memory management for developers, enabling seamless sharing of knowledge across applications.
image: https://kognite.dev/opengraph-image?9bbedd21f58f623d
json_schemas:
- name: PostApiContextAssembleRequest
  property_count: 4
  slug: kognite-dev-post-api-context-assemble-request
- name: PostApiContextBlocksImportRequest
  property_count: 4
  slug: kognite-dev-post-api-context-blocks-import-request
- name: PostApiMemoriesIngestRequest
  property_count: 5
  slug: kognite-dev-post-api-memories-ingest-request
- name: PostApiMemoriesReviewRequest
  property_count: 2
  slug: kognite-dev-post-api-memories-review-request
- name: PostApiSkillsImportRequest
  property_count: 3
  slug: kognite-dev-post-api-skills-import-request
- name: PutApiContextBlocksLabelRequest
  property_count: 5
  slug: kognite-dev-put-api-context-blocks-label-request
jsonld:
- class_count: 9
  name: Kognite Dev Context
  property_count: 21
  slug: kognite-dev-context
layout: provider
modified: '2026-11-13'
name: Kognite
nav: Providers
network: true
overview: 'Kognite is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Platform, and MCP.


  The Kognite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kognite''s developer surface includes CLI, authentication, changelog, getting-started guide, API reference, documentation, engineering blog, and 18 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Kognite API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: kognite-dev-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 35.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kognite-dev/kognite-dev-2026-12-08T223241.png
security:
- kind: authentication
  name: Kognite Authentication
  slug: kognite-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kognite Domain Security
  slug: kognite-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kognite-dev
tags:
- Company
- Artificial Intelligence
- Memory
- Platform
- MCP
website: https://kognite.dev/
---
