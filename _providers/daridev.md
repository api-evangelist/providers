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
  - sandbox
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://routing.dari.dev
  baseurl_source: declared
  description: 'Dari''s routing gateway at routing.dari.dev. It serves the OpenAI-compatible Chat Completions and Responses router endpoints and Messages (send to /v1 with a Routing API key and model "dari/routing"), '
  name: Dari Router and Link API
  slug: daridev-api
- description: The management API at https://api.dari.dev, which backs the dari CLI. It manages routers, API keys, credentials, evals, organization members and invitations under /v1/organizations/{org}/. Routing act
  name: Dari Management API
  slug: daridev-management-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/daridev/rate-limits/daridev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daridev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/daridev/plans/daridev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daridev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/daridev/rules/daridev-rules.yml
  title: ''
  type: Spectral
  url: rules/daridev-rules.yml
- group: design
  href: https://artifacts.apis.io/daridev/json-ld/daridev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/daridev-context.jsonld
- group: design
  href: https://artifacts.apis.io/daridev/vocabulary/daridev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/daridev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/daridev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/daridev/data-model/daridev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/daridev-data-model.yml
- group: design
  href: https://artifacts.apis.io/daridev/components/daridev-components.yml
  title: ''
  type: Components
  url: components/daridev-components.yml
- group: build
  href: https://artifacts.apis.io/daridev/cli/daridev-cli.yml
  title: ''
  type: CLI
  url: cli/daridev-cli.yml
- group: operate
  href: https://artifacts.apis.io/daridev/changelog/daridev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/daridev-changelog.yml
- group: design
  href: https://artifacts.apis.io/daridev/conventions/daridev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/daridev-conventions.yml
- group: start
  href: https://artifacts.apis.io/daridev/sandbox/daridev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/daridev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/daridev/authentication/daridev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daridev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/daridev/scopes/daridev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/daridev-scopes.yml
- group: design
  href: https://artifacts.apis.io/daridev/lifecycle/daridev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/daridev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/daridev/errors/daridev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/daridev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/daridev/conformance/daridev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daridev-conformance.yml
- group: other
  href: https://artifacts.apis.io/daridev/overlays/daridev-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/daridev-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/daridev/llms/daridev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daridev-llms.txt
- group: other
  href: https://artifacts.apis.io/daridev/a2a/daridev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/daridev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/daridev/well-known/daridev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daridev-well-known.yml
- group: other
  href: https://artifacts.apis.io/daridev/hosts/daridev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daridev-hosts.yml
- group: build
  href: https://artifacts.apis.io/daridev/integrations/daridev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/daridev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/daridev/vendors/daridev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daridev-vendors.yml
- group: build
  href: https://artifacts.apis.io/daridev/packages/daridev-packages.yml
  title: ''
  type: SDKs
  url: packages/daridev-packages.yml
- group: build
  href: https://artifacts.apis.io/daridev/packages/daridev-packages.yml
  title: ''
  type: Packages
  url: packages/daridev-packages.yml
- group: auth
  href: https://artifacts.apis.io/daridev/security/daridev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daridev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dari.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dari.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dari.dev/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dari.dev/api-reference/router/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://dari.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://dari.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mupt-ai
- group: start
  title: ''
  type: Login
  url: https://app.dari.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dari.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dari.dev/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/daridotdev
created: '2026-12-15'
description: Dari (dari.dev, operated by Mupt, Inc.) is a model router for AI coding agents. It runs Claude Code, Codex, OpenCode, Pi and other agents through one endpoint. It pools several Claude and ChatGPT subscriptions with your own provider API keys and falls back between them as limits are reached. On each turn it sends easy work to cheaper models and hard work to frontier models, and it shows per-turn traces with the model and cost. It offers OpenAI-compatible Chat Completions and Responses router APIs, a Link SDK for connecting user subscriptions, a CLI, an open-weight routing model and an open-source gateway. Dari is backed by Y Combinator.
image: https://dari.dev/landing/og-image.png
json_schemas:
- name: GetV1LinkGrantsResponse
  property_count: 1
  slug: daridev-get-v1-link-grants-response
- name: PostV1LinkEndpointsRequest
  property_count: 2
  slug: daridev-post-v1-link-endpoints-request
- name: PostV1LinkLinkTokenCreateRequest
  property_count: 3
  slug: daridev-post-v1-link-link-token-create-request
- name: PostV1LinkRegisterRequest
  property_count: 3
  slug: daridev-post-v1-link-register-request
- name: PutV1LinkGrantsGrantIdBudgetRequest
  property_count: 1
  slug: daridev-put-v1-link-grants-grant-id-budget-request
- name: PutV1LinkGrantsGrantIdLimitsRequest
  property_count: 1
  slug: daridev-put-v1-link-grants-grant-id-limits-request
jsonld:
- class_count: 12
  name: Daridev Context
  property_count: 11
  slug: daridev-context
layout: provider
modified: '2026-12-15'
name: Dari
nav: Providers
network: true
overview: 'Dari is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Router and Link API, and 1 more. Tagged areas include Company, Artificial Intelligence, LLM Routing, Model Router, and Coding Agents.


  The Dari catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dari''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, API reference, and 31 more developer resources.'
plans:
- name: Dari Plans Pricing
  plan_count: 3
  slug: daridev-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Dari Rate Limits
  slug: daridev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Dari API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: daridev-rules
scopes:
- name: Dari Scopes
  scope_count: 1
  slug: daridev-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 49.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.37
  coverage:
    artifact_dirs: 32
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dari Authentication
  slug: daridev-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Dari Domain Security
  slug: daridev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: connect-and-govern-a-link-user
  slug: daridev-connect-and-govern-a-link-user
  url: https://artifacts.apis.io/daridev/skills/daridev-connect-and-govern-a-link-user.md
- name: route-a-model-request
  slug: daridev-route-a-model-request
  url: https://artifacts.apis.io/daridev/skills/daridev-route-a-model-request.md
slug: daridev
tags:
- Company
- Artificial Intelligence
- LLM Routing
- Model Router
- Coding Agents
- AI Gateway
- Developer Tools
- OpenAI-Compatible
website: https://dari.dev
---
