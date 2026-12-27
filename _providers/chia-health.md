---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Chia Health Agentic Access
  operation_count: 4
  slug: chia-health-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: Public GraphQL endpoint for the Chia compound reference (56 monographs with evidence grade, dated US legal status, dosing and safety), advertised in chia.health/llms.txt with the example query { compo
  name: Chia Compound Reference GraphQL API
  slug: chia-compound-reference-graphql-api
- baseURL: https://api.production.invalid
  baseurl_source: declared
  description: Immutable approved care-program publications.
  name: Chia Health Catalog API
  slug: chia-health-catalog-api
- baseURL: https://api.production.invalid
  baseurl_source: declared
  description: Opaque 15-minute browser handoffs created only after the user affirmatively accepts the catalog disclosure. Sandbox is synthetic; activated production enters Chia's real co-branded purchase journey.
  name: Chia Health Handoff sessions API
  slug: chia-health-handoff-sessions-api
- baseURL: https://api.production.invalid
  baseurl_source: declared
  description: Synthetic settlement fixtures in sandbox. Production returns only immutable, append-only statement revisions explicitly released by Finance.
  name: Chia Health Settlements API
  slug: chia-health-settlements-api
- baseURL: https://api.production.invalid
  baseurl_source: declared
  description: Signed synthetic deliveries to the pre-registered environment endpoint.
  name: Chia Health Webhook tests API
  slug: chia-health-webhook-tests-api
artifact_total: 23
asyncapis:
- description: Outbound, partner- and environment-isolated, at-least-once synthetic webhook tests for endpoint.test, catalog.updated, and settlement_summary.finalized receiver shapes. Version 2.1 emits no live busin
  name: Chia Partner Webhooks
  slug: chia-health-partner-webhooks-asyncapi
common:
- group: agent
  href: https://artifacts.apis.io/chia-health/agentic-access/chia-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chia-health-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chia-health/rate-limits/chia-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chia-health-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/chia-health/rules/chia-health-rules.yml
  title: ''
  type: Spectral
  url: rules/chia-health-rules.yml
- group: design
  href: https://artifacts.apis.io/chia-health/json-ld/chia-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chia-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/chia-health/vocabulary/chia-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chia-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chia-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chia-health/asyncapi/chia-health-partner-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/chia-health-partner-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/chia-health/data-model/chia-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chia-health-data-model.yml
- group: operate
  href: https://artifacts.apis.io/chia-health/changelog/chia-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chia-health-changelog.yml
- group: design
  href: https://artifacts.apis.io/chia-health/conventions/chia-health-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chia-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/chia-health/conventions/chia-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chia-health-conventions.yml
- group: start
  href: https://artifacts.apis.io/chia-health/sandbox/chia-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chia-health-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://partners.chia.health/docs/versioning-and-changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://partners.chia.health/docs/status/
- group: design
  href: https://artifacts.apis.io/chia-health/lifecycle/chia-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chia-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chia-health/errors/chia-health-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chia-health-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chia-health/errors/chia-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chia-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chia-health/conformance/chia-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chia-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/chia-health/overlays/chia-health-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chia-health-partner-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chia-health/llms/chia-health-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chia-health-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/chia-health/llms/chia-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chia-health-llms.txt
- group: build
  href: https://artifacts.apis.io/chia-health/mcp/chia-health-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chia-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chia-health/mcp/chia-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chia-health-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chia-health/well-known/chia-health-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chia-health-partners-security.txt
- group: agent
  href: https://artifacts.apis.io/chia-health/well-known/chia-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chia-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/chia-health/hosts/chia-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chia-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/chia-health/integrations/chia-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chia-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chia-health/vendors/chia-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chia-health-vendors.yml
- group: build
  href: https://artifacts.apis.io/chia-health/packages/chia-health-packages.yml
  title: ''
  type: Packages
  url: packages/chia-health-packages.yml
- group: auth
  href: https://artifacts.apis.io/chia-health/authentication/chia-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chia-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chia-health/security/chia-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chia-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chia.health/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partners.chia.health/
- group: docs
  title: ''
  type: Documentation
  url: https://partners.chia.health/
- group: docs
  title: ''
  type: APIReference
  url: https://partners.chia.health/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://partners.chia.health/docs/quickstart/
- group: design
  title: ''
  type: Webhooks
  url: https://partners.chia.health/docs/webhooks/
- group: operate
  title: ''
  type: ChangeLog
  url: https://partners.chia.health/docs/versioning-and-changelog/
- group: build
  title: ''
  type: SDKs
  url: https://partners.chia.health/docs/typescript-sdk/
- group: auth
  title: ''
  type: Security
  url: https://partners.chia.health/docs/security-and-legal/
- group: docs
  title: ''
  type: OpenAPI
  url: https://partners.chia.health/openapi.yaml
- group: docs
  title: ''
  type: AsyncAPI
  url: https://partners.chia.health/asyncapi.yaml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://partners.chia.health/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://chia.health/blog
- group: start
  title: ''
  type: Login
  url: https://chia.health/auth/sign-in
- group: operate
  title: ''
  type: Support
  url: mailto:support@chia.health
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chia-health
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chia.health/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chia.health/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/chia-health/terms/chia-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chia-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chia-health/privacy/chia-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chia-health-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/chia-health/deprecation/chia-health-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/chia-health-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/chia-health/eligibility/chia-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chia-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chia-health/ai-preferences/chia-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chia-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chia-health/data-license/chia-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chia-health-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chia-health/skills
created: '2026-11-03'
description: Chia Health, Inc. (Chia) is a US telehealth company offering physician-supervised peptide and prescription treatments, including GLP-1 weight loss medications (semaglutide, tirzepatide), sermorelin, NAD+, glutathione, GHK-Cu, PT-141 and menopause hormone therapy, prescribed by US-licensed clinicians and delivered to the patient's door, with HSA/FSA eligibility. For developers it publishes the Chia Partner API at partners.chia.health, a server-to-server API for approved care-program marketplace partners covering catalog publications, consent-gated handoff sessions, settlements and signed webhooks, with an OpenAPI 3.1 and AsyncAPI 3.0 contract, a TypeScript SDK (@chiahealth/partner), and a remote MCP server (health.chia/chia-mcp) listed in the MCP registry.
image: https://chia.health/assets/og-image-v2.jpg
json_schemas:
- name: CatalogList
  property_count: 4
  slug: chia-health-catalog-list
- name: HandoffSessionRequest
  property_count: 3
  slug: chia-health-handoff-session-request
- name: HandoffSessionResponse
  property_count: 5
  slug: chia-health-handoff-session-response
- name: SettlementList
  property_count: 5
  slug: chia-health-settlement-list
- name: WebhookTestRequest
  property_count: 1
  slug: chia-health-webhook-test-request
- name: WebhookTestResponse
  property_count: 7
  slug: chia-health-webhook-test-response
jsonld:
- class_count: 35
  name: Chia Health Context
  property_count: 150
  slug: chia-health-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.chia.health over streamable HTTP requiring OAuth; 34 tools listed.
  name: Chia Health MCP Server
  slug: chia-health
modified: '2026-11-03'
name: Chia Health
nav: Providers
network: true
overview: 'Chia Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Handoff sessions API, Settlements API, and 2 more. Tagged areas include Company, Telehealth, Healthcare, Peptides, and GLP-1.


  The Chia Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Chia Health''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 49 more developer resources.'
plans:
- name: Chia Health Plans Pricing
  plan_count: 0
  slug: chia-health-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Chia Health Rate Limits
  slug: chia-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Chia Health API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 5
  slug: chia-health-rules
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.54
  coverage:
    artifact_dirs: 39
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 76.0
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 81.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chia-health/chia-health-2026-12-08T195920.png
security:
- kind: authentication
  name: Chia Health Authentication
  slug: chia-health-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Chia Health Domain Security
  slug: chia-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: chia-health-catalog-to-handoff
  slug: chia-health-catalog-to-handoff
  url: https://artifacts.apis.io/chia-health/skills/chia-health-catalog-to-handoff.md
- name: chia-health-settlement-reconciliation
  slug: chia-health-settlement-reconciliation
  url: https://artifacts.apis.io/chia-health/skills/chia-health-settlement-reconciliation.md
- name: chia-health-webhook-test
  slug: chia-health-webhook-test
  url: https://artifacts.apis.io/chia-health/skills/chia-health-webhook-test.md
slug: chia-health
tags:
- Company
- Telehealth
- Healthcare
- Peptides
- GLP-1
- Weight Loss
- Partner API
- MCP
website: https://chia.health/
---
