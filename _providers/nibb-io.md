---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: Nibb Agentic Access
  operation_count: 60
  slug: nibb-io-agentic-access
  summary_line: 60 operations · 27 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server for the Nibb food journal. Assistants connect with OAuth 2.1 (dynamic client registration, PKCE S256) and can log, change and read meals, targets, settings, weights a
  name: Nibb MCP Server
  slug: nibb-mcp
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The captures API from Nibb, for captures.
  name: Nibb Captures API
  slug: nibb-io-captures-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The chat API from Nibb, for chat.
  name: Nibb Chat API
  slug: nibb-io-chat-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The connections API from Nibb, for connections.
  name: Nibb Connections API
  slug: nibb-io-connections-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The demo API from Nibb, for demo.
  name: Nibb Demo API
  slug: nibb-io-demo-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The export API from Nibb, for export.
  name: Nibb Export API
  slug: nibb-io-export-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The foods API from Nibb, for foods.
  name: Nibb Foods API
  slug: nibb-io-foods-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The health API from Nibb, for health.
  name: Nibb Health API
  slug: nibb-io-health-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The journal-context API from Nibb, for journal-context.
  name: Nibb Journal Context API
  slug: nibb-io-journal-context-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The mcp-guide API from Nibb, for mcp-guide.
  name: Nibb MCP Guide API
  slug: nibb-io-mcp-guide-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The meal-variants API from Nibb, for meal-variants.
  name: Nibb Meal Variants API
  slug: nibb-io-meal-variants-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The meals API from Nibb, for meals.
  name: Nibb Meals API
  slug: nibb-io-meals-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The nutrition API from Nibb, for nutrition.
  name: Nibb Nutrition API
  slug: nibb-io-nutrition-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The photos API from Nibb, for photos.
  name: Nibb Photos API
  slug: nibb-io-photos-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The progress-report API from Nibb, for progress-report.
  name: Nibb Progress Report API
  slug: nibb-io-progress-report-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The saved-meals API from Nibb, for saved-meals.
  name: Nibb Saved Meals API
  slug: nibb-io-saved-meals-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The settings API from Nibb, for settings.
  name: Nibb Settings API
  slug: nibb-io-settings-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The status API from Nibb, for status.
  name: Nibb Status API
  slug: nibb-io-status-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The summary API from Nibb, for summary.
  name: Nibb Summary API
  slug: nibb-io-summary-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The sync API from Nibb, for sync.
  name: Nibb Sync API
  slug: nibb-io-sync-api
- baseURL: https://nibb.io
  baseurl_source: declared
  description: The weights API from Nibb, for weights.
  name: Nibb Weights API
  slug: nibb-io-weights-api
artifact_total: 39
common:
- group: agent
  href: https://artifacts.apis.io/nibb-io/agentic-access/nibb-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nibb-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nibb-io/rate-limits/nibb-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nibb-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nibb-io/plans/nibb-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nibb-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nibb-io/rules/nibb-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nibb-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nibb-io/json-ld/nibb-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nibb-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nibb-io/vocabulary/nibb-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nibb-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nibb-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nibb-io/data-model/nibb-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nibb-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nibb-io/conventions/nibb-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nibb-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nibb-io/conventions/nibb-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nibb-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nibb-io/scopes/nibb-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nibb-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/nibb-io/lifecycle/nibb-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nibb-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nibb-io/errors/nibb-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nibb-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nibb-io/conformance/nibb-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nibb-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nibb-io/mcp/nibb-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nibb-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nibb-io/well-known/nibb-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nibb-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nibb-io/hosts/nibb-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nibb-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nibb-io/integrations/nibb-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nibb-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nibb-io/vendors/nibb-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nibb-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nibb-io/authentication/nibb-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nibb-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nibb.io/
- group: auth
  href: https://artifacts.apis.io/nibb-io/security/nibb-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nibb-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://nibb.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://nibb.io/connections/mcp
- group: operate
  title: ''
  type: Support
  url: https://nibb.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nibb.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nibb.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://nibb.io/?signin=1
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://nibb.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://nibb.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nibb.io/privacy
created: '2026-12-25'
description: Nibb is a beta calorie and food logging app (iOS and web at nibb.io) that lets people describe meals by text, photo or voice and saves an editable calorie and macro estimate. It publishes an OpenAPI description of its journal API (meals, captures, saved meals, foods, weights, photos, settings, Apple Health sync, export) and runs a remote MCP server at https://nibb.io/mcp secured with OAuth 2.1, so assistants such as Claude and ChatGPT can log and read the same food journal. Operated by Noah VanSickle; free during beta.
image: https://nibb.io/icon.svg?v=corner-bite
json_schemas:
- name: CaptureInput
  property_count: 7
  slug: nibb-io-capture-input
- name: Capture
  property_count: 7
  slug: nibb-io-capture
- name: FoodItem
  property_count: 14
  slug: nibb-io-food-item
- name: Food
  property_count: 12
  slug: nibb-io-food
- name: Meal
  property_count: 16
  slug: nibb-io-meal
- name: Settings
  property_count: 9
  slug: nibb-io-settings
jsonld:
- class_count: 9
  name: Nibb Io Context
  property_count: 53
  slug: nibb-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at nibb.io over streamable HTTP requiring OAuth.
  name: Nibb MCP Server
  slug: nibb-mcp-server
modified: '2026-12-25'
name: Nibb
nav: Providers
network: true
overview: 'Nibb publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Captures API, Chat API, Connections API, and 18 more. Tagged areas include Company, Nutrition, Food Logging, Calorie Tracking, and Health.


  The Nibb catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nibb''s developer surface includes authentication, documentation, getting-started guide, support, signup flow, and 26 more developer resources.'
plans:
- name: Nibb Plans Pricing
  plan_count: 1
  slug: nibb-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Nibb Rate Limits
  slug: nibb-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Nibb API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 5
  slug: nibb-io-rules
scopes:
- name: Nibb Scopes
  scope_count: 1
  slug: nibb-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.18
      facet: regulatory
      mean: 12.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 45.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.77
  coverage:
    artifact_dirs: 25
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 39.0
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Nibb Authentication
  slug: nibb-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nibb Domain Security
  slug: nibb-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: nibb-correct-a-meal
  slug: nibb-io-correct-a-meal
  url: https://artifacts.apis.io/nibb-io/skills/nibb-io-correct-a-meal.md
- name: nibb-daily-check-in
  slug: nibb-io-daily-check-in
  url: https://artifacts.apis.io/nibb-io/skills/nibb-io-daily-check-in.md
- name: nibb-log-a-meal-from-text
  slug: nibb-io-log-a-meal-from-text
  url: https://artifacts.apis.io/nibb-io/skills/nibb-io-log-a-meal-from-text.md
slug: nibb-io
tags:
- Company
- Nutrition
- Food Logging
- Calorie Tracking
- Health
- MCP
- Consumer App
website: https://nibb.io/
---
