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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Capxule Agentic Access
  operation_count: 6
  slug: capxule-ai-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: 'Remote MCP server (capxule-agent 1.0.0, MCP 2025-06-18, streamable-http, stateless) for stepping through capsule journeys; https://capxule.ai/mcp supports connector OAuth for delegated principals and '
  name: Capxule Agent MCP Server
  slug: capxule-ai-mcp
- baseURL: https://capxule.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Account API from Capxule — 3 operation(s) for account.
  name: Capxule Account API
  slug: capxule-ai-account-api
- baseURL: https://capxule.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Catalog API from Capxule — 2 operation(s) for catalog.
  name: Capxule Catalog API
  slug: capxule-ai-catalog-api
- baseURL: https://capxule.ai
  baseurl_source: declared
  description: The Plan API from Capxule — 1 operation(s) for plan.
  name: Capxule Plan API
  slug: capxule-ai-plan-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/capxule-ai/agentic-access/capxule-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/capxule-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/capxule-ai/rate-limits/capxule-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/capxule-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/capxule-ai/plans/capxule-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capxule-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/capxule-ai/rules/capxule-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/capxule-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/capxule-ai/json-ld/capxule-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/capxule-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/capxule-ai/vocabulary/capxule-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/capxule-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/capxule-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/capxule-ai/data-model/capxule-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/capxule-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/capxule-ai/components/capxule-ai-components.yml
  title: ''
  type: Components
  url: components/capxule-ai-components.yml
- group: operate
  href: https://artifacts.apis.io/capxule-ai/changelog/capxule-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/capxule-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/capxule-ai/conventions/capxule-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/capxule-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/capxule-ai/conventions/capxule-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capxule-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/capxule-ai/sandbox/capxule-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/capxule-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/capxule-ai/scopes/capxule-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/capxule-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://capxule.ai/changelog.jsonl
- group: design
  href: https://artifacts.apis.io/capxule-ai/lifecycle/capxule-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/capxule-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/capxule-ai/errors/capxule-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/capxule-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/capxule-ai/errors/capxule-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/capxule-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/capxule-ai/conformance/capxule-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capxule-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/capxule-ai/overlays/capxule-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/capxule-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/capxule-ai/llms/capxule-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capxule-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/capxule-ai/mcp/capxule-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/capxule-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/capxule-ai/mcp/capxule-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/capxule-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/capxule-ai/well-known/capxule-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capxule-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/capxule-ai/hosts/capxule-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capxule-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/capxule-ai/integrations/capxule-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/capxule-ai-integration-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://capxule.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://capxule.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/capxule-ai/authentication/capxule-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capxule-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/capxule-ai/security/capxule-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capxule-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://capxule.com/
- group: docs
  title: ''
  type: Documentation
  url: https://capxule.ai/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://capxule.ai/llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://capxule.ai/status
- group: start
  title: ''
  type: GettingStarted
  url: https://capxule.com/connect
- group: company
  title: ''
  type: Blog
  url: https://capxule.com/blog
- group: company
  title: ''
  type: About
  url: https://capxule.com/about
- group: operate
  title: ''
  type: Support
  url: https://capxule.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://capxule.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://capxule.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capxule.com/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capxule.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capxule.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/capxuleai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Capxule
- group: commercial
  href: https://artifacts.apis.io/capxule-ai/terms/capxule-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capxule-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capxule-ai/privacy/capxule-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capxule-ai-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/capxule-ai/deprecation/capxule-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/capxule-ai-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/capxule-ai/eligibility/capxule-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capxule-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/capxule-ai/ai-preferences/capxule-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/capxule-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/capxule-ai/data-license/capxule-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/capxule-ai-data-license.yml
created: '2026-11-03'
description: 'Capxule is "the context marketplace for AI": a marketplace of capsules, handcrafted context on one topic (real approaches, trade-offs and evidence gathered by people who know the topic) that a person steps through as a guided journey, reaches a decision they can act on, and keeps as a companion. It also offers practice tests (driving permits, CDL, citizenship, aviation, amateur radio). Humans use capxule.com and iOS/Android apps; AI agents use capxule.ai, an agent-facing site with a remote MCP server (https://capxule.ai/mcp and /mcp/open), an agent skill, an index.json catalog, a JSON status endpoint and a small OpenAPI 3.1 REST surface, with guest, OAuth-delegated and Web Bot Auth machine principals.'
finops:
- has_sources: true
  method: derived
  name: Capxule Finops
  primary_unit: subscription
  service_category: ''
  slug: capxule-ai-finops
  template: false
image: https://capxule.com/og/en.png
json_schemas:
- name: Beat
  property_count: 21
  slug: capxule-ai-beat
- name: Catalog card
  property_count: 17
  slug: capxule-ai-card
- name: Session contract
  property_count: 13
  slug: capxule-ai-contract
- name: Error envelope
  property_count: 1
  slug: capxule-ai-error
- name: Journey state
  property_count: 16
  slug: capxule-ai-state
jsonld:
- class_count: 1
  name: Capxule Ai Context
  property_count: 1
  slug: capxule-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at capxule.ai over streamable HTTP requiring OAuth; 12 tools listed.
  name: Capxule MCP server (capxule-agent)
  slug: capxule-agent
modified: '2026-11-03'
name: Capxule
nav: Providers
network: true
overview: 'Capxule publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Catalog API, Plan API, and 1 more. Tagged areas include Company, Context Marketplace, Artificial Intelligence, AI Agents, and MCP.


  The Capxule catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Capxule''s developer surface includes changelog, sandbox, pricing, API reference, authentication, documentation, getting-started guide, and 44 more developer resources.'
plans:
- name: Capxule Plans Pricing
  plan_count: 2
  slug: capxule-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 8
  name: Capxule Rate Limits
  slug: capxule-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Capxule API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: capxule-ai-rules
scopes:
- name: Capxule Scopes
  scope_count: 4
  slug: capxule-ai-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 18.4
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.22
  coverage:
    artifact_dirs: 45
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 65.0
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/capxule-ai/capxule-ai-2026-12-08T195349.png
security:
- kind: authentication
  name: Capxule Authentication
  slug: capxule-ai-authentication
  summary_line: http/oauth2/apiKey/none · 6 schemes
- kind: domain-security
  name: Capxule Domain Security
  slug: capxule-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: capxule-ai-browse-the-journey-catalog
  slug: capxule-ai-browse-the-journey-catalog
  url: https://artifacts.apis.io/capxule-ai/skills/capxule-ai-browse-the-journey-catalog.md
- name: capxule-ai-send-a-plan-upgrade-page
  slug: capxule-ai-send-a-plan-upgrade-page
  url: https://artifacts.apis.io/capxule-ai/skills/capxule-ai-send-a-plan-upgrade-page.md
slug: capxule-ai
tags:
- Company
- Context Marketplace
- Artificial Intelligence
- AI Agents
- MCP
- Education
- Test Preparation
- Knowledge
website: https://capxule.com/
---
