---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Core diagram API for Flowboard.
  name: Flowboard Core Diagram API
  slug: flowboard-core-diagram-api
- description: 'Flowboard API as documented publicly: 23 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Flowboard API
  slug: flowboard-studio-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/flowboard-studio/plans/flowboard-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowboard-studio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flowboard-studio/rules/flowboard-studio-rules.yml
  title: ''
  type: Spectral
  url: rules/flowboard-studio-rules.yml
- group: design
  href: https://artifacts.apis.io/flowboard-studio/json-ld/flowboard-studio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowboard-studio-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowboard-studio/vocabulary/flowboard-studio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowboard-studio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flowboard-studio/data-model/flowboard-studio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowboard-studio-data-model.yml
- group: auth
  href: https://artifacts.apis.io/flowboard-studio/authentication/flowboard-studio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowboard-studio-authentication.yml
- group: design
  href: https://artifacts.apis.io/flowboard-studio/conformance/flowboard-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowboard-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowboard-studio/llms/flowboard-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowboard-studio-llms.txt
- group: other
  href: https://artifacts.apis.io/flowboard-studio/hosts/flowboard-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowboard-studio-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowboard.studio/privacy
- group: start
  title: ''
  type: Login
  url: https://flowboard.studio/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://flowboard.studio/developers/quickstart.sh
- group: docs
  title: ''
  type: APIReference
  url: https://flowboard.studio/developers
- group: auth
  href: https://artifacts.apis.io/flowboard-studio/security/flowboard-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowboard-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowboard.studio/
- group: docs
  title: ''
  type: Documentation
  url: https://flowboard.studio/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://flowboard.studio/pricing
- group: operate
  title: ''
  type: Support
  url: https://flowboard.studio/support
created: '2026-11-08'
description: Flowboard provides an AI-native architecture whiteboard that lets users draw, edit, and automate system models visually. It supports Markdown, JSON, and YAML formats, offers a REST and MCP interface for automation, and includes features like portable source, nested views, and animated data flows. The platform aims to simplify complex architecture documentation and enable seamless integration with AI agents.
image: https://flowboard.studio/social-preview.png?v=20260909
json_schemas:
- name: PostApiDiagramsRequest
  property_count: 7
  slug: flowboard-studio-post-api-diagrams-request
- name: PutApiOrganizationsAcmeRetentionRequest
  property_count: 3
  slug: flowboard-studio-put-api-organizations-acme-retention-request
- name: PutApiOrganizationsAcmeSsoRequest
  property_count: 7
  slug: flowboard-studio-put-api-organizations-acme-sso-request
jsonld:
- class_count: 3
  name: Flowboard Studio Context
  property_count: 10
  slug: flowboard-studio-context
layout: provider
modified: '2026-11-08'
name: Flowboard
nav: Providers
network: true
overview: 'Flowboard is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Architecture, Whiteboard, Visualization, and Automation.


  The Flowboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flowboard''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, support, and 12 more developer resources.'
plans:
- name: Flowboard Plans Pricing
  plan_count: 3
  slug: flowboard-studio-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Flowboard API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 1
  slug: flowboard-studio-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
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
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowboard-studio/flowboard-studio-2026-12-08T210034.png
security:
- kind: authentication
  name: Flowboard Authentication
  slug: flowboard-studio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flowboard Domain Security
  slug: flowboard-studio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flowboard-studio
tags:
- Artificial Intelligence
- Architecture
- Whiteboard
- Visualization
- Automation
website: https://flowboard.studio/
---
