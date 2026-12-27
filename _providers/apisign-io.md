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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: APISign Agentic Access
  operation_count: 35
  slug: apisign-io-agentic-access
  summary_line: 35 operations · 17 acting
api_count: 1
apis:
- baseURL: https://apisign.io/api
  baseurl_source: declared
  description: Manage API keys
  name: APISign API Keys API
  slug: apisign-io-api-keys-api
- baseURL: https://apisign.io/api
  baseurl_source: declared
  description: Create, manage, and track contracts
  name: APISign Contracts API
  slug: apisign-io-contracts-api
- baseURL: https://apisign.io/api
  baseurl_source: declared
  conformant_ops: 2
  description: Unauthenticated service checks
  name: APISign Health API
  slug: apisign-io-health-api
- baseURL: https://apisign.io/api
  baseurl_source: declared
  description: Organization details and audit trail
  name: APISign Organization API
  slug: apisign-io-organization-api
- baseURL: https://apisign.io/api
  baseurl_source: declared
  description: Manage reusable contract templates
  name: APISign Templates API
  slug: apisign-io-templates-api
- baseURL: https://apisign.io/api
  baseurl_source: declared
  description: Configure webhook endpoints for events
  name: APISign Webhooks API
  slug: apisign-io-webhooks-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/apisign-io/capabilities/apisign-io-capability-edges.yml
  title: APISign Business Capability Map
  type: CapabilityMap
  url: capabilities/apisign-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apisign-io/agentic-access/apisign-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apisign-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/apisign-io/plans/apisign-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apisign-io-plans-pricing.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://apisign.io/mcp
- group: agent
  href: https://artifacts.apis.io/apisign-io/mcp/apisign-io-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/apisign-io-mcp.yml
- group: agent
  title: ''
  type: X-MCPServerCard
  url: https://apisign.io/.well-known/mcp.json
- group: auth
  href: https://artifacts.apis.io/apisign-io/scopes/apisign-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apisign-io-scopes.yml
- group: auth
  title: ''
  type: X-OAuthProtectedResource
  url: https://apisign.io/.well-known/oauth-protected-resource/mcp
- group: auth
  title: ''
  type: X-OAuthAuthorizationServer
  url: https://apisign.io/.well-known/oauth-authorization-server
- group: design
  title: ''
  type: Webhooks
  url: https://apisign.io/docs/api/webhooks
- group: docs
  title: ''
  type: X-OpenAPICanonical
  url: https://apisign.io/api/openapi
- group: design
  href: https://artifacts.apis.io/apisign-io/rules/apisign-io-rules.yml
  title: ''
  type: Spectral
  url: rules/apisign-io-rules.yml
- group: design
  href: https://artifacts.apis.io/apisign-io/json-ld/apisign-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apisign-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/apisign-io/vocabulary/apisign-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apisign-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apisign-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apisign-io/data-model/apisign-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apisign-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/apisign-io/cli/apisign-io-cli.yml
  title: ''
  type: CLI
  url: cli/apisign-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/apisign-io/authentication/apisign-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apisign-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/apisign-io/errors/apisign-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apisign-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apisign-io/conformance/apisign-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apisign-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apisign-io/llms/apisign-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apisign-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/apisign-io/well-known/apisign-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apisign-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/apisign-io/hosts/apisign-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apisign-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/apisign-io/packages/apisign-io-packages.yml
  title: ''
  type: SDKs
  url: packages/apisign-io-packages.yml
- group: build
  href: https://artifacts.apis.io/apisign-io/packages/apisign-io-packages.yml
  title: ''
  type: Packages
  url: packages/apisign-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apisign.io/terms
- group: operate
  title: ''
  type: Support
  url: https://apisign.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apisign.io/privacy
- group: auth
  href: https://artifacts.apis.io/apisign-io/security/apisign-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apisign-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apisign.io/
- group: docs
  title: ''
  type: Documentation
  url: https://apisign.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://apisign.io/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apisign.io/docs
- group: company
  title: ''
  type: Blog
  url: https://apisign.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://apisign.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://apisign.io/register
- group: commercial
  href: https://artifacts.apis.io/apisign-io/terms/apisign-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apisign-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apisign-io/privacy/apisign-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apisign-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apisign-io/eligibility/apisign-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apisign-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apisign-io/data-license/apisign-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apisign-io-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://apisign.io/mcp
  - status: 200
    url: https://apisign.io/
  reason: partner-login
  state: gated
created: '2026-11-01'
description: APISign provides a pay‑per‑contract e‑signature service tailored for AI agents and developers. It offers an MCP server, a REST API and a CLI that let agents draft contracts, send them for legally binding signatures, and track the signing process. Pricing is $0.25 per contract with 20 free contracts to start and no monthly fees. The platform supports Markdown and Word documents, returns sealed PDFs, and includes audit logs for compliance.
finops:
- has_sources: true
  method: derived
  name: APISign Finops
  primary_unit: ''
  service_category: ''
  slug: apisign-io-finops
  template: true
image: https://apisign.io/android-chrome-512x512.png
json_schemas:
- name: ApiKeyPermission
  property_count: 0
  slug: apisign-io-api-key-permission
- name: ApiKey
  property_count: 7
  slug: apisign-io-api-key
- name: ContractAuditLog
  property_count: 14
  slug: apisign-io-contract-audit-log
- name: Contract
  property_count: 18
  slug: apisign-io-contract
- name: CreateContractRequest
  property_count: 9
  slug: apisign-io-create-contract-request
- name: CreateTemplateRequest
  property_count: 2
  slug: apisign-io-create-template-request
- name: CreateWebhookRequest
  property_count: 4
  slug: apisign-io-create-webhook-request
- name: FileUploadRequest
  property_count: 2
  slug: apisign-io-file-upload-request
- name: Organization
  property_count: 13
  slug: apisign-io-organization
- name: StoredFields
  property_count: 2
  slug: apisign-io-stored-fields
- name: Template
  property_count: 9
  slug: apisign-io-template
- name: UpdateContractRequest
  property_count: 8
  slug: apisign-io-update-contract-request
- name: UpdateTemplateRequest
  property_count: 4
  slug: apisign-io-update-template-request
- name: UpdateWebhookRequest
  property_count: 6
  slug: apisign-io-update-webhook-request
- name: VerificationResult
  property_count: 6
  slug: apisign-io-verification-result
- name: WebhookDelivery
  property_count: 14
  slug: apisign-io-webhook-delivery
- name: WebhookDeliveryStatus
  property_count: 0
  slug: apisign-io-webhook-delivery-status
- name: WebhookEventType
  property_count: 0
  slug: apisign-io-webhook-event-type
- name: Webhook
  property_count: 10
  slug: apisign-io-webhook
jsonld:
- class_count: 30
  name: Apisign Io Context
  property_count: 92
  slug: apisign-io-context
layout: provider
mcp_servers:
- description: ''
  name: APISign MCP Server
  slug: mcp
modified: '2026-11-10'
name: APISign
nav: Providers
network: true
overview: 'APISign publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including API Keys API, Contracts API, Health API, and 3 more. Tagged areas include E-Signature, Artificial Intelligence, MCP, Contracts, and Developer Platform.


  The APISign catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  APISign''s developer surface includes CLI, authentication, support, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: APISign Plans Pricing
  plan_count: 3
  slug: apisign-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: APISign Rate Limits
  slug: apisign-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: APISign API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: apisign-io-rules
scopes:
- name: APISign Scopes
  scope_count: 2
  slug: apisign-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.44
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 62.9
    developer_ergonomics: 69.1
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apisign-io/apisign-io-2026-12-08T192437.png
security:
- kind: authentication
  name: APISign Authentication
  slug: apisign-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: APISign Domain Security
  slug: apisign-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: create-contract
  slug: apisign-io-create-contract
  url: https://artifacts.apis.io/apisign-io/skills/apisign-io-create-contract.md
- name: list-templates
  slug: apisign-io-list-templates
  url: https://artifacts.apis.io/apisign-io/skills/apisign-io-list-templates.md
slug: apisign-io
tags:
- E-Signature
- Artificial Intelligence
- MCP
- Contracts
- Developer Platform
website: https://apisign.io/
---
