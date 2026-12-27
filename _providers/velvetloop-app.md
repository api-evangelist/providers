---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: VelvetLoop Agentic Access
  operation_count: 21
  slug: velvetloop-app-agentic-access
  summary_line: 21 operations · 11 acting
api_count: 1
apis:
- baseURL: https://velvetloop.app/api/v1
  baseurl_source: declared
  description: REST API for listing models, quoting credits, queuing image/video/audio generations and batches, managing locked characters, rendering reels and syncing and distributing media to connected Fanvue acco
  name: VelvetLoop Public API
  slug: velvetloop-public-api
- description: Remote Streamable HTTP MCP server exposing VelvetLoop generation, character, reel and Fanvue delivery tools to AI agents with a Bearer API key.
  name: VelvetLoop MCP Server
  slug: velvetloop-mcp-server
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/velvetloop-app/integrations/velvetloop-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/velvetloop-app-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/velvetloop-app/agentic-access/velvetloop-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/velvetloop-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/velvetloop-app/rate-limits/velvetloop-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/velvetloop-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/velvetloop-app/plans/velvetloop-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/velvetloop-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/velvetloop-app/rules/velvetloop-app-rules.yml
  title: ''
  type: Spectral
  url: rules/velvetloop-app-rules.yml
- group: design
  href: https://artifacts.apis.io/velvetloop-app/json-ld/velvetloop-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/velvetloop-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/velvetloop-app/vocabulary/velvetloop-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/velvetloop-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/velvetloop-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/velvetloop-app/data-model/velvetloop-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/velvetloop-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/velvetloop-app/cli/velvetloop-app-cli.yml
  title: ''
  type: CLI
  url: cli/velvetloop-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/velvetloop-app/changelog/velvetloop-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/velvetloop-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/velvetloop-app/conventions/velvetloop-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/velvetloop-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/velvetloop-app/conventions/velvetloop-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/velvetloop-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/velvetloop-app/errors/velvetloop-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/velvetloop-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/velvetloop-app/conformance/velvetloop-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/velvetloop-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/velvetloop-app/llms/velvetloop-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/velvetloop-app-llms.txt
- group: build
  href: https://artifacts.apis.io/velvetloop-app/mcp/velvetloop-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/velvetloop-app-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/velvetloop-app/hosts/velvetloop-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/velvetloop-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/velvetloop-app/vendors/velvetloop-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/velvetloop-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/velvetloop-app/authentication/velvetloop-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/velvetloop-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/velvetloop-app/security/velvetloop-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velvetloop-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://velvetloop.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://velvetloop.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://velvetloop.app/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://velvetloop.app/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://velvetloop.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://velvetloop.app/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://velvetloop.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://velvetloop.app/terms
created: '2026-12-18'
description: VelvetLoop, operated by Arco Labs LLC, is an open-model AI creator studio for synthetic adult (18+) creator personas and agencies. It offers character-locked image and video generation, auto-edited 9:16 reels, same-scene PPV sets and 4K enhancement, with Fanvue Vault, feed and DM delivery, exposed headlessly through a REST API described in OpenAPI 3.1, a remote Streamable HTTP MCP server, a CLI and an llms.txt index.
image: https://velvetloop.app/og-image.jpg?v=3
json_schemas:
- name: CharacterSingleResponse
  property_count: 2
  slug: velvetloop-app-character-single-response
- name: CreateBatchResponse
  property_count: 4
  slug: velvetloop-app-create-batch-response
- name: CreateCharacterRequest
  property_count: 7
  slug: velvetloop-app-create-character-request
- name: GetBatchResponse
  property_count: 3
  slug: velvetloop-app-get-batch-response
- name: ListCharactersResponse
  property_count: 3
  slug: velvetloop-app-list-characters-response
- name: UpdateCharacterRequest
  property_count: 11
  slug: velvetloop-app-update-character-request
jsonld:
- class_count: 29
  name: Velvetloop App Context
  property_count: 141
  slug: velvetloop-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at velvetloop.app over streamable HTTP requiring an API key; 15 tools listed.
  name: VelvetLoop MCP server
  slug: velvetloop-mcp-server
modified: '2026-12-18'
name: VelvetLoop
nav: Providers
network: true
overview: 'VelvetLoop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Company, Generative AI, Image Generation, Video Generation, and Creator Economy.


  The VelvetLoop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VelvetLoop''s developer surface includes CLI, changelog, authentication, documentation, pricing, support, and 23 more developer resources.'
plans:
- name: VelvetLoop Plans Pricing
  plan_count: 5
  slug: velvetloop-app-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: VelvetLoop Rate Limits
  slug: velvetloop-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: VelvetLoop API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 5
  slug: velvetloop-app-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 17.9
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.9
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VelvetLoop Authentication
  slug: velvetloop-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: VelvetLoop Domain Security
  slug: velvetloop-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: velvetloop-fanvue-delivery
  slug: velvetloop-app-fanvue-delivery
  url: https://artifacts.apis.io/velvetloop-app/skills/velvetloop-app-fanvue-delivery.md
- name: velvetloop-generate-media
  slug: velvetloop-app-generate-media
  url: https://artifacts.apis.io/velvetloop-app/skills/velvetloop-app-generate-media.md
slug: velvetloop-app
tags:
- Company
- Generative AI
- Image Generation
- Video Generation
- Creator Economy
- MCP
- Content Creation
website: https://velvetloop.app
---
