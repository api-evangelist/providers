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
    cli: full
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://picturebooks.io/agent/v1
  baseurl_source: declared
  description: REST API for agents and scripts to register and verify an agent account, submit illustrated storybook generation jobs, poll job status, list and read generated books, generate single illustrations, ma
  name: PictureBooks Agent API
  slug: picturebooks-agent-api
- description: Remote Model Context Protocol endpoint behind the PictureBooks ChatGPT plugin, protected by OAuth 2.0 (authorization server auth.picturebooks.io, scopes picturebooks:read and picturebooks:generate). S
  name: PictureBooks MCP Server
  slug: picturebooks-mcp
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/picturebooks-io/overlays/picturebooks-io-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/picturebooks-io-agent-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/picturebooks-io/mcp/picturebooks-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/picturebooks-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/picturebooks-io/mcp/picturebooks-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/picturebooks-io-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/picturebooks-io/plans/picturebooks-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/picturebooks-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/picturebooks-io/rules/picturebooks-io-rules.yml
  title: ''
  type: Spectral
  url: rules/picturebooks-io-rules.yml
- group: design
  href: https://artifacts.apis.io/picturebooks-io/json-ld/picturebooks-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/picturebooks-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/picturebooks-io/vocabulary/picturebooks-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/picturebooks-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/picturebooks-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/picturebooks-io/data-model/picturebooks-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/picturebooks-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/picturebooks-io/cli/picturebooks-io-cli.yml
  title: ''
  type: CLI
  url: cli/picturebooks-io-cli.yml
- group: design
  href: https://artifacts.apis.io/picturebooks-io/conventions/picturebooks-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/picturebooks-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/picturebooks-io/conventions/picturebooks-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/picturebooks-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/picturebooks-io/authentication/picturebooks-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/picturebooks-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/picturebooks-io/scopes/picturebooks-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/picturebooks-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/picturebooks-io/lifecycle/picturebooks-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/picturebooks-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/picturebooks-io/errors/picturebooks-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/picturebooks-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/picturebooks-io/conformance/picturebooks-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/picturebooks-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/picturebooks-io/well-known/picturebooks-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/picturebooks-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/picturebooks-io/hosts/picturebooks-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/picturebooks-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/picturebooks-io/integrations/picturebooks-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/picturebooks-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/picturebooks-io/vendors/picturebooks-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/picturebooks-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/picturebooks-io/packages/picturebooks-io-packages.yml
  title: ''
  type: SDKs
  url: packages/picturebooks-io-packages.yml
- group: build
  href: https://artifacts.apis.io/picturebooks-io/packages/picturebooks-io-packages.yml
  title: ''
  type: Packages
  url: packages/picturebooks-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://picturebooks.io/
- group: auth
  href: https://artifacts.apis.io/picturebooks-io/security/picturebooks-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picturebooks-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://picturebooks.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://picturebooks.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://picturebooks.io/developers#api
- group: start
  title: ''
  type: GettingStarted
  url: https://picturebooks.io/developers#quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://picturebooks.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picturebooks.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picturebooks.io/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://picturebooks.io/faq
- group: company
  title: ''
  type: About
  url: https://picturebooks.io/about
- group: operate
  title: ''
  type: Support
  url: mailto:support@picturebooks.io
- group: start
  title: ''
  type: SignUp
  url: https://picturebooks.io/developers#quick-start
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://picturebooks.io/family-safety-privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://picturebooks.io/family-safety-privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://picturebooks.io/mcp
  - status: 200
    url: https://picturebooks.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: PictureBooks (PictureBooks.io) is an AI storybook generator that turns a child's favorite people, places and everyday moments into personalized illustrated picture books, with interactive stories, narration, PDF downloads and printed books. For agents and developers it offers an Agent API at picturebooks.io/agent/v1 (register an agent, submit a story job, poll it, read books and generate single illustrations, paid with image credits), a bundled CLI and storybook skill for Codex and Claude Code, and an OAuth-protected remote MCP endpoint behind its ChatGPT plugin.
image: https://picturebooks.io/og-image.jpg
json_schemas:
- name: GetBillingStatusResponse
  property_count: 3
  slug: picturebooks-io-get-billing-status-response
- name: GetUsageResponse
  property_count: 3
  slug: picturebooks-io-get-usage-response
- name: PostImagesRequest
  property_count: 1
  slug: picturebooks-io-post-images-request
- name: PostKeysRequest
  property_count: 2
  slug: picturebooks-io-post-keys-request
- name: PostStoriesRequest
  property_count: 2
  slug: picturebooks-io-post-stories-request
- name: PostVerifyRequest
  property_count: 2
  slug: picturebooks-io-post-verify-request
jsonld:
- class_count: 18
  name: Picturebooks Io Context
  property_count: 24
  slug: picturebooks-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at picturebooks.io requiring OAuth; 5 tools listed.
  name: PictureBooks MCP server
  slug: picturebooks
modified: '2026-12-25'
name: PictureBooks
nav: Providers
network: true
overview: 'PictureBooks is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Agent API, and 1 more. Tagged areas include Company, Artificial Intelligence, Children, Books, and Storytelling.


  The PictureBooks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PictureBooks'' developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, FAQ, and 31 more developer resources.'
plans:
- name: PictureBooks Plans Pricing
  plan_count: 4
  slug: picturebooks-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: PictureBooks Rate Limits
  slug: picturebooks-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: PictureBooks API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: picturebooks-io-rules
scopes:
- name: PictureBooks Scopes
  scope_count: 10
  slug: picturebooks-io-scopes
  summary_line: 10 scopes
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    base: 44.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.38
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 71.5
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: coppa
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PictureBooks Authentication
  slug: picturebooks-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PictureBooks Domain Security
  slug: picturebooks-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: picturebooks-create-storybook
  slug: picturebooks-io-create-storybook
  url: https://artifacts.apis.io/picturebooks-io/skills/picturebooks-io-create-storybook.md
- name: picturebooks-manage-credits
  slug: picturebooks-io-manage-credits
  url: https://artifacts.apis.io/picturebooks-io/skills/picturebooks-io-manage-credits.md
slug: picturebooks-io
tags:
- Company
- Artificial Intelligence
- Children
- Books
- Storytelling
- Image Generation
- MCP
- Agents
website: https://picturebooks.io/
---
