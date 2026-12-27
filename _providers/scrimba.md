---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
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
  score: 39.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://scrimba.com/api/v1
  baseurl_source: declared
  description: 'REST API that turns a prompt or uploaded documents into a narrated Scrimba Explain video: create explainers, poll their status, list and delete them, read the cited transcript and redo broken slides. '
  name: Scrimba Explain API
  slug: scrimba-explain-api
- description: 'Remote streamable-HTTP MCP server that lets an AI agent author a Scrimba explainer itself: open an explainer stream, append lesson chunks, finish it, and group explainers into a playlist. Explainers s'
  name: Scrimba Explain MCP Server
  slug: scrimba-explain-mcp
- description: Second remote MCP endpoint for agent plugins and CI jobs, with no sign-in and no API key; explainers created through it are unlisted from the start so the link can be posted in a pull request or chat.
  name: Scrimba Explain Agent Plugin and CI MCP Endpoint
  slug: scrimba-explain-pr-mcp
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/scrimba/rate-limits/scrimba-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrimba-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrimba/plans/scrimba-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrimba-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrimba/rules/scrimba-rules.yml
  title: ''
  type: Spectral
  url: rules/scrimba-rules.yml
- group: design
  href: https://artifacts.apis.io/scrimba/json-ld/scrimba-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrimba-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrimba/vocabulary/scrimba-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrimba-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scrimba/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrimba/data-model/scrimba-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrimba-data-model.yml
- group: design
  href: https://artifacts.apis.io/scrimba/components/scrimba-components.yml
  title: ''
  type: Components
  url: components/scrimba-components.yml
- group: design
  href: https://artifacts.apis.io/scrimba/conventions/scrimba-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scrimba-conventions.yml
- group: design
  href: https://artifacts.apis.io/scrimba/conventions/scrimba-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scrimba-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scrimba/authentication/scrimba-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrimba-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scrimba/scopes/scrimba-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scrimba-scopes.yml
- group: design
  href: https://artifacts.apis.io/scrimba/lifecycle/scrimba-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scrimba-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scrimba/errors/scrimba-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrimba-error-codes.yml
- group: design
  href: https://artifacts.apis.io/scrimba/conformance/scrimba-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrimba-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrimba/llms/scrimba-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrimba-llms.txt
- group: build
  href: https://artifacts.apis.io/scrimba/mcp/scrimba-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/scrimba-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scrimba/mcp/scrimba-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrimba-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scrimba/well-known/scrimba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrimba-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrimba/hosts/scrimba-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scrimba-hosts.yml
- group: build
  href: https://artifacts.apis.io/scrimba/integrations/scrimba-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/scrimba-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scrimba/vendors/scrimba-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scrimba-vendors.yml
- group: build
  href: https://artifacts.apis.io/scrimba/packages/scrimba-packages.yml
  title: ''
  type: SDKs
  url: packages/scrimba-packages.yml
- group: build
  href: https://artifacts.apis.io/scrimba/packages/scrimba-packages.yml
  title: ''
  type: Packages
  url: packages/scrimba-packages.yml
- group: company
  title: ''
  type: Website
  url: https://scrimba.com
- group: auth
  href: https://artifacts.apis.io/scrimba/security/scrimba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrimba-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scrimba.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scrimba.com/explain/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scrimba.com/explain/your-first-explainer
- group: commercial
  title: ''
  type: Pricing
  url: https://scrimba.com/our-pricing
- group: operate
  title: ''
  type: Support
  url: https://scrimba.com/help
- group: company
  title: ''
  type: Blog
  url: https://scrimba.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scrimba
- group: operate
  title: ''
  type: Roadmap
  url: https://scrimba.com/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrimba.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrimba.com/privacy-policy
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/nDebDaqCcR
- group: other
  title: ''
  type: Subprocessors
  url: https://scrimba.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://scrimba.com/privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://scrimba.com/privacy-policy
created: '2026-12-23'
description: 'Scrimba is a Norwegian interactive learning platform (Scrimba AS, Oslo) for learning to code, built around scrims: screencasts in which the learner can pause the teacher and edit the code in the video, with courses and career paths in frontend, backend, fullstack and AI engineering. Its Explain product turns a prompt, a document or a codebase into a narrated video explainer, and is exposed to developers as a REST API under scrimba.com/api/v1 with bearer API keys, and to AI agents as remote MCP servers, a Claude Code plugin, an OpenAI plugin and a GitHub Action for pull-request explainers.'
image: https://scrimba.com/favicon.ico
json_schemas:
- name: GetApiV1ExplainersIdResponse
  property_count: 17
  slug: scrimba-get-api-v1-explainers-id-response
- name: GetApiV1ExplainersIdTranscriptResponse
  property_count: 3
  slug: scrimba-get-api-v1-explainers-id-transcript-response
- name: GetApiV1MeResponse
  property_count: 7
  slug: scrimba-get-api-v1-me-response
- name: PostApiV1ExplainersIdSlidesSlideRedoResponse
  property_count: 15
  slug: scrimba-post-api-v1-explainers-id-slides-slide-redo-response
- name: PostApiV1ExplainersRequest
  property_count: 8
  slug: scrimba-post-api-v1-explainers-request
- name: PostApiV1ExplainersResponse
  property_count: 15
  slug: scrimba-post-api-v1-explainers-response
jsonld:
- class_count: 8
  name: Scrimba Context
  property_count: 30
  slug: scrimba-context
layout: provider
mcp_servers:
- description: Remote MCP server at scrimba.com over streamable HTTP; 4 tools listed.
  name: Scrimba Explain MCP
  slug: scrimba-explain
modified: '2026-12-23'
name: Scrimba
nav: Providers
network: true
overview: 'Scrimba is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Explain API, and 2 more. Tagged areas include Company, Education, Learning, Coding Courses, and Video.


  The Scrimba catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scrimba''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, engineering blog, and 33 more developer resources.'
plans:
- name: Scrimba Plans Pricing
  plan_count: 3
  slug: scrimba-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 7
  name: Scrimba Rate Limits
  slug: scrimba-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Scrimba API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: scrimba-rules
scopes:
- name: Scrimba Scopes
  scope_count: 1
  slug: scrimba-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 18.4
      score: 37.4
      weight: 0.15
    base: 44.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.93
  coverage:
    artifact_dirs: 26
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 38.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Scrimba Authentication
  slug: scrimba-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Scrimba Domain Security
  slug: scrimba-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: scrimba-create-explainer-video
  slug: scrimba-create-explainer-video
  url: https://artifacts.apis.io/scrimba/skills/scrimba-create-explainer-video.md
- name: scrimba-manage-explainers
  slug: scrimba-manage-explainers
  url: https://artifacts.apis.io/scrimba/skills/scrimba-manage-explainers.md
slug: scrimba
tags:
- Company
- Education
- Learning
- Coding Courses
- Video
- Artificial Intelligence
- Explainers
- MCP
- Developer Tools
website: https://scrimba.com
---
