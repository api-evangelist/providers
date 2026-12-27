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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Decision Models Agentic Access
  operation_count: 46
  slug: decisionmodels-io-agentic-access
  summary_line: 46 operations · 24 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Account API from Decision Models, for account.
  name: Decision Models Account API
  slug: decisionmodels-io-account-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Api Keys API from Decision Models, for api keys.
  name: Decision Models Api Keys API
  slug: decisionmodels-io-api-keys-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Auth API from Decision Models, for auth.
  name: Decision Models Auth API
  slug: decisionmodels-io-auth-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Balance API from Decision Models, for balance.
  name: Decision Models Balance API
  slug: decisionmodels-io-balance-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Billing API from Decision Models, for billing.
  name: Decision Models Billing API
  slug: decisionmodels-io-billing-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Dashboard API from Decision Models, for dashboard.
  name: Decision Models Dashboard API
  slug: decisionmodels-io-dashboard-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Decisions API from Decision Models, for decisions.
  name: Decision Models Decisions API
  slug: decisionmodels-io-decisions-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Dpa API from Decision Models, for dpa.
  name: Decision Models Dpa API
  slug: decisionmodels-io-dpa-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Hosting API from Decision Models, for hosting.
  name: Decision Models Hosting API
  slug: decisionmodels-io-hosting-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Legal API from Decision Models, for legal.
  name: Decision Models Legal API
  slug: decisionmodels-io-legal-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Models API from Decision Models, for models.
  name: Decision Models Models API
  slug: decisionmodels-io-models-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Multimodal API from Decision Models, for multimodal.
  name: Decision Models Multimodal API
  slug: decisionmodels-io-multimodal-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Network API from Decision Models, for network.
  name: Decision Models Network API
  slug: decisionmodels-io-network-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Promo API from Decision Models, for promo.
  name: Decision Models Promo API
  slug: decisionmodels-io-promo-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Session API from Decision Models, for session.
  name: Decision Models Session API
  slug: decisionmodels-io-session-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Systemone API from Decision Models, for systemone.
  name: Decision Models Systemone API
  slug: decisionmodels-io-systemone-api
- baseURL: https://api.decisionmodels.io
  baseurl_source: declared
  description: The Usage API from Decision Models, for usage.
  name: Decision Models Usage API
  slug: decisionmodels-io-usage-api
artifact_total: 37
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://api.decisionmodels.io/mcp
- group: build
  href: https://artifacts.apis.io/decisionmodels-io/integrations/decisionmodels-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/decisionmodels-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/decisionmodels-io/agentic-access/decisionmodels-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/decisionmodels-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/decisionmodels-io/rate-limits/decisionmodels-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decisionmodels-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/decisionmodels-io/plans/decisionmodels-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decisionmodels-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/decisionmodels-io/rules/decisionmodels-io-rules.yml
  title: ''
  type: Spectral
  url: rules/decisionmodels-io-rules.yml
- group: design
  href: https://artifacts.apis.io/decisionmodels-io/json-ld/decisionmodels-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/decisionmodels-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/decisionmodels-io/vocabulary/decisionmodels-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/decisionmodels-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/decisionmodels-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/decisionmodels-io/data-model/decisionmodels-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/decisionmodels-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/decisionmodels-io/changelog/decisionmodels-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/decisionmodels-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/decisionmodels-io/conventions/decisionmodels-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/decisionmodels-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/decisionmodels-io/conventions/decisionmodels-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/decisionmodels-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://decisionmodels.io/trust
- group: auth
  href: https://artifacts.apis.io/decisionmodels-io/authentication/decisionmodels-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/decisionmodels-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/decisionmodels-io/lifecycle/decisionmodels-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/decisionmodels-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/decisionmodels-io/errors/decisionmodels-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/decisionmodels-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/decisionmodels-io/conformance/decisionmodels-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/decisionmodels-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/decisionmodels-io/overlays/decisionmodels-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decisionmodels-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/decisionmodels-io/llms/decisionmodels-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/decisionmodels-io-llms.txt
- group: build
  href: https://artifacts.apis.io/decisionmodels-io/mcp/decisionmodels-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/decisionmodels-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/decisionmodels-io/well-known/decisionmodels-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/decisionmodels-io-security.txt
- group: agent
  href: https://artifacts.apis.io/decisionmodels-io/well-known/decisionmodels-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decisionmodels-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/decisionmodels-io/hosts/decisionmodels-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/decisionmodels-io-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.decisionmodels.io</code
- group: auth
  href: https://artifacts.apis.io/decisionmodels-io/security/decisionmodels-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/decisionmodels-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/decisionmodels-io/security/decisionmodels-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/decisionmodels-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/decisionmodels-io/security/decisionmodels-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decisionmodels-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decisionmodels.io/
- group: docs
  title: ''
  type: Documentation
  url: https://decisionmodels.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://decisionmodels.io/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://decisionmodels.io/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://decisionmodels.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://decisionmodels.io/pricing
- group: start
  title: ''
  type: Login
  url: https://decisionmodels.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://decisionmodels.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://decisionmodels.io/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://decisionmodels.io/status
- group: auth
  title: ''
  type: Security
  url: https://decisionmodels.io/security
- group: start
  title: ''
  type: Sandbox
  url: https://decisionmodels.io/dashboard/playground
created: '2026-12-24'
description: 'Decision Models is an EU-hosted service that runs open-weight decision models behind a Jev-compatible API: developers route support tickets, classify and moderate content, and score drafts, getting typed answers with probabilities, including image decisions via a multimodal endpoint. Accounts sign in by email link or Google, create API keys and prepay from EUR 1. Operated by productivity-boost.com Betriebs UG (haftungsbeschränkt) & Co. KG, Passau, Germany; not affiliated with TypeSafe AI (Jev).'
image: https://decisionmodels.io/assets/dm-mark-fullbleed-512.png
json_schemas:
- name: ApiKeyCreatedResponse
  property_count: 15
  slug: decisionmodels-io-api-key-created-response
- name: ApiKeySummary
  property_count: 13
  slug: decisionmodels-io-api-key-summary
- name: DecisionsRequest
  property_count: 3
  slug: decisionmodels-io-decisions-request
- name: MagicLinkRequest
  property_count: 5
  slug: decisionmodels-io-magic-link-request
- name: MultimodalRequest
  property_count: 4
  slug: decisionmodels-io-multimodal-request
- name: SystemOneRequest
  property_count: 4
  slug: decisionmodels-io-system-one-request
jsonld:
- class_count: 64
  name: Decisionmodels Io Context
  property_count: 136
  slug: decisionmodels-io-context
layout: provider
mcp_servers:
- description: ''
  name: Decision Models MCP Server
  slug: mcp
modified: '2026-12-24'
name: Decision Models
nav: Providers
network: true
overview: 'Decision Models publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Api Keys API, Auth API, and 14 more. Tagged areas include Company, Artificial Intelligence, Classification, Content Moderation, and Decision Models.


  The Decision Models catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Decision Models'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, sandbox, and 33 more developer resources.'
plans:
- name: Decision Models Plans Pricing
  plan_count: 4
  slug: decisionmodels-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 7
  name: Decision Models Rate Limits
  slug: decisionmodels-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Decision Models API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 4
  slug: decisionmodels-io-rules
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 74.6
    developer_ergonomics: 57.6
    discoverability: 90.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Decision Models Authentication
  slug: decisionmodels-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Decision Models Domain Security
  slug: decisionmodels-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Decision Models Vulnerability Disclosure
  slug: decisionmodels-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Decision Models Trust Center
  slug: decisionmodels-io-trust-center
  summary_line: ISO 27001
skill_count: 4
skills:
- name: check-balance-and-usage
  slug: decisionmodels-io-check-balance-and-usage
  url: https://artifacts.apis.io/decisionmodels-io/skills/decisionmodels-io-check-balance-and-usage.md
- name: make-a-typed-text-decision
  slug: decisionmodels-io-make-a-typed-text-decision
  url: https://artifacts.apis.io/decisionmodels-io/skills/decisionmodels-io-make-a-typed-text-decision.md
- name: make-an-image-decision
  slug: decisionmodels-io-make-an-image-decision
  url: https://artifacts.apis.io/decisionmodels-io/skills/decisionmodels-io-make-an-image-decision.md
- name: run-a-structured-decision
  slug: decisionmodels-io-run-a-structured-decision
  url: https://artifacts.apis.io/decisionmodels-io/skills/decisionmodels-io-run-a-structured-decision.md
slug: decisionmodels-io
tags:
- Company
- Artificial Intelligence
- Classification
- Content Moderation
- Decision Models
- Machine Learning
- Ticket Routing
- EU-hosted
website: https://decisionmodels.io/
---
