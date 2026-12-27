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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 4
  name: Apier Agentic Access
  operation_count: 122
  slug: apier-no-agentic-access
  summary_line: 122 operations · 32 acting · 4 human-in-the-loop
api_count: 3
apis:
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: 'Consumer self-serve account management — sign-up, magic-link request, key issuance. The /api/v1/account/signup endpoint is `security: []` on purpose: an unauthenticated visitor can request a magic lin'
  name: Apier.no Account API
  slug: apier-no-account-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: Brønnøysund Enhetsregisteret context surface — agent-shaped company profile reads. NLOD-licensed public data; role codes only, never personal identifiers (two-layer defense).
  name: Apier.no Brreg API
  slug: apier-no-brreg-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: Cross-source change archive — detected archive events from Brreg, Altinn, DigDir, Norges Bank, NAV Aa-registeret, and Skatteetaten Tier 2 sub-results (MVA-register + Skatteoppgjør). Each row's derived
  name: Apier.no Changes API
  slug: apier-no-changes-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: Reads over the Registry Engine's two-tier company model (Tier 1 public Brønnøysund data + Tier 2 gated commercial metrics).
  name: Apier.no Company API
  slug: apier-no-company-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  conformant_ops: 5
  description: Agent-first discovery manifest. `/v1/capabilities` is the machine-readable menu of every callable capability; `llms.txt` and `workflows.json` are the prose and recipe counterparts.
  name: Apier.no Discovery API
  slug: apier-no-discovery-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  conformant_ops: 1
  description: Non-product endpoints (health checks, discovery).
  name: Apier.no Infrastructure API
  slug: apier-no-infrastructure-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  conformant_ops: 1
  description: The Knowledge Catalog — canonical, machine-readable topic records answering what an agent needs to KNOW about Norwegian company authority and government-integration subjects (Altinn System Users, Mask
  name: Apier.no Knowledge API
  slug: apier-no-knowledge-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: Zero-auth GDPR transparency endpoints — Article 15 access requests via DSR. Rate-limited per IP (10/min, lower than Category A's 1000/min) so the surface cannot be used as a name-enumeration bulk-expo
  name: Apier.no Privacy API
  slug: apier-no-privacy-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  conformant_ops: 7
  description: Free, zero-auth endpoints. Rate-limited per-IP (soft cap 1000/min). Distribution infrastructure, not revenue — these exist so agents can discover the API surface and answer baseline regulatory questio
  name: Apier.no Public API
  slug: apier-no-public-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  conformant_ops: 1
  description: Zero-auth, deterministic, CORS-open mirrors of every Category B company endpoint. Returns synthetic Norwegian company fixtures so agents can test failure-flows without provisioning an Apier API key, w
  name: Apier.no Sandbox API
  slug: apier-no-sandbox-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: Pro-tier change-detection webhook subscriptions. Consumers register a webhook URL + filter; Apier fires HMAC-SHA256-signed deliveries when matching change-archive events appear. SSRF-resistant (privat
  name: Apier.no Subscriptions API
  slug: apier-no-subscriptions-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: 'Human-in-the-loop approval tokens: after a human operator confirms a medium- or high-risk action in the consumer UI, the consumer mints a single-use approval token bound to the consumer, organisation '
  name: Apier.no Auth Gateway API
  slug: apier-no-auth-gateway-api
- description: 'Hosted Model Context Protocol server exposing machine-verifiable Norwegian company authority to AI agents: company status, roles and the register''s coded signing authority, each answer stamped with it'
  name: Apier MCP Server
  slug: apier-no-mcp-server
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: Withdrawn (2026-10-21). The filing-action surface (`POST /api/v1/actions/execute` in dry-run and live mode, the pending-action approve / reject / status routes) answers HTTP 410 `CAPABILITY_WITHDRAWN`
  name: Apier Actions API
  slug: apier-no-actions-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: Administrative endpoints for managing consumers and API keys. Requires ADMIN_API_KEY.
  name: Apier Admin API
  slug: apier-no-admin-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: Withdrawn (2026-10-21). The Altinn-sourced authorisation surface (acting-capacity resolution over Altinn roles and delegations) answers HTTP 410 `CAPABILITY_WITHDRAWN`; its paths and schemas stay publ
  name: Apier Altinn API
  slug: apier-no-altinn-api
- baseURL: https://www.apier.no
  baseurl_source: declared
  description: Withdrawn (2026-10-21). The fullmakt line (agent principals, brokered Altinn systembruker delegations, their receipts and revocation) answers HTTP 410 `CAPABILITY_WITHDRAWN` on every call; the paths a
  name: Apier Fullmakt API
  slug: apier-no-fullmakt-api
artifact_total: 40
asyncapis:
- description: ''
  name: Apier No Webhooks
  slug: apier-no-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/apier-no/scopes/apier-no-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apier-no-scopes.yml
- group: build
  href: https://artifacts.apis.io/apier-no/packages/apier-no-packages.yml
  title: ''
  type: SDKs
  url: packages/apier-no-packages.yml
- group: build
  href: https://artifacts.apis.io/apier-no/packages/apier-no-packages.yml
  title: ''
  type: Packages
  url: packages/apier-no-packages.yml
- group: other
  href: https://artifacts.apis.io/apier-no/capabilities/apier-no-capability-edges.yml
  title: Apier.no Business Capability Map
  type: CapabilityMap
  url: capabilities/apier-no-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/apier-no/finops/apier-no-finops.yml
  title: ''
  type: FinOps
  url: finops/apier-no-finops.yml
- group: operate
  href: https://artifacts.apis.io/apier-no/changelog/apier-no-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apier-no-changelog.yml
- group: build
  href: https://artifacts.apis.io/apier-no/integrations/apier-no-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apier-no-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/apier-no/agentic-access/apier-no-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apier-no-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apier-no/rate-limits/apier-no-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apier-no-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apier-no/plans/apier-no-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apier-no-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apier-no/rules/apier-no-rules.yml
  title: ''
  type: Spectral
  url: rules/apier-no-rules.yml
- group: design
  href: https://artifacts.apis.io/apier-no/json-ld/apier-no-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apier-no-context.jsonld
- group: design
  href: https://artifacts.apis.io/apier-no/vocabulary/apier-no-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apier-no-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apier-no/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apier-no/asyncapi/apier-no-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apier-no-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apier-no/data-model/apier-no-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apier-no-data-model.yml
- group: design
  href: https://artifacts.apis.io/apier-no/conventions/apier-no-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/apier-no-conventions.yml
- group: design
  href: https://artifacts.apis.io/apier-no/conventions/apier-no-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apier-no-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.apier.no/trust
- group: auth
  href: https://artifacts.apis.io/apier-no/authentication/apier-no-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apier-no-authentication.yml
- group: design
  href: https://artifacts.apis.io/apier-no/lifecycle/apier-no-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apier-no-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apier-no/errors/apier-no-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apier-no-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apier-no/conformance/apier-no-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apier-no-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apier-no/llms/apier-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apier-no-llms.txt
- group: agent
  href: https://artifacts.apis.io/apier-no/mcp/apier-no-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apier-no-mcp.yml
- group: auth
  href: https://artifacts.apis.io/apier-no/well-known/apier-no-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apier-no-security.txt
- group: auth
  href: https://artifacts.apis.io/apier-no/well-known/apier-no-apier-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apier-no-apier-security.txt
- group: agent
  href: https://artifacts.apis.io/apier-no/well-known/apier-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apier-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/apier-no/hosts/apier-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apier-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/apier-no/vendors/apier-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apier-no-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.apier.no/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.apier.no/sandbox
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.apier.no/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.apier.no/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/apier-no/security/apier-no-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apier-no-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apier-no/security/apier-no-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apier-no-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apier-no/security/apier-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apier-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apier.no/
- group: docs
  title: ''
  type: Documentation
  url: https://www.apier.no/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.apier.no/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apier.no/pricing/company-data
- group: company
  title: ''
  type: Blog
  url: https://www.apier.no/blog
- group: operate
  title: ''
  type: Support
  url: https://www.apier.no/support
- group: operate
  title: ''
  type: Roadmap
  url: https://www.apier.no/roadmap
- group: start
  title: ''
  type: Login
  url: https://www.apier.no/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apier.no/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apier.no/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://apier.betteruptime.com/
- group: commercial
  href: https://artifacts.apis.io/apier-no/terms/apier-no-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apier-no-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apier-no/privacy/apier-no-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apier-no-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apier-no/eligibility/apier-no-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apier-no-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apier-no/ai-preferences/apier-no-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apier-no-ai-preferences.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apier-no
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apier.no/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.apier.no/.well-known/agent-skills/index.json
- group: other
  title: ''
  type: APIsJSON
  url: https://www.apier.no/apis.json
created: '2026-11-01'
description: 'Apier (apier.no) serves machine-verifiable Norwegian company data through a public REST API and a hosted MCP server: company status, roles, obligations, deadlines, annual accounts and the register''s coded signing authority (signaturrett and prokura), sourced from Brønnøysundregistrene under NLOD with history and signed receipts. Access is self-serve: a free key on signup, keyless public and sandbox endpoints, and metered reads paid from a prepaid NOK wallet topped up in the dashboard. The Altinn, fullmakt, filing-action and delegation surfaces were withdrawn on 2026-10-21 and answer HTTP 410.'
finops:
- has_sources: true
  method: derived
  name: Apier Finops
  primary_unit: ''
  service_category: ''
  slug: apier-no-finops
  template: true
image: https://www.apier.no/logo.svg
json_schemas:
- name: CompanyContext
  property_count: 22
  slug: apier-no-company-context
- name: CompanyVerification
  property_count: 15
  slug: apier-no-company-verification
- name: ErrorCode
  property_count: 0
  slug: apier-no-error-code
- name: SandboxMeta
  property_count: 15
  slug: apier-no-sandbox-meta
- name: SignedReceipt
  property_count: 12
  slug: apier-no-signed-receipt
- name: TrustMetadata
  property_count: 25
  slug: apier-no-trust-metadata
jsonld:
- class_count: 113
  name: Apier No Context
  property_count: 363
  slug: apier-no-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.apier.no requiring OAuth; 24 tools listed.
  name: Apier MCP server
  slug: apier-mcp-server
modified: '2026-12-16'
name: Apier
nav: Providers
network: true
overview: 'Apier publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Apier.no Account API, Apier.no Brreg API, Apier.no Changes API, and 14 more. Tagged areas include Norwegian, Company Data, MCP, Verification, and Norwegian company data.


  The Apier catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Apier''s developer surface includes changelog, authentication, sandbox, getting-started guide, documentation, API reference, pricing, and 49 more developer resources.'
plans:
- name: Apier Plans Pricing
  plan_count: 4
  slug: apier-no-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Apier Rate Limits
  slug: apier-no-rate-limits
rules:
- authorship: generated
  effective_rule_count: 120
  extends:
  - spectral:oas
  name: Apier API Rules
  rule_count: 79
  severity_counts:
    error: 61
    hint: 0
    info: 3
    warn: 15
  slug: apier-no-rules
scopes:
- name: Apier Scopes
  scope_count: 15
  slug: apier-no-scopes
  summary_line: 15 scopes
score:
  band: exemplar
  composite: 77.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.72
  coverage:
    artifact_dirs: 49
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 35.6
    contract_quality: 77.3
    developer_ergonomics: 66.7
    discoverability: 96.7
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 77.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apier-no/apier-no-2026-12-08T192421.png
security:
- kind: authentication
  name: Apier Authentication
  slug: apier-no-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Apier Domain Security
  slug: apier-no-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Apier Vulnerability Disclosure
  slug: apier-no-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Apier Trust Center
  slug: apier-no-trust-center
  summary_line: GDPR
skill_count: 4
skills:
- name: apier-no-check-company-compliance
  slug: apier-no-check-company-compliance
  url: https://artifacts.apis.io/apier-no/skills/apier-no-check-company-compliance.md
- name: apier-no-manage-api-keys
  slug: apier-no-manage-api-keys
  url: https://artifacts.apis.io/apier-no/skills/apier-no-manage-api-keys.md
- name: apier-no-manage-subscriptions
  slug: apier-no-manage-subscriptions
  url: https://artifacts.apis.io/apier-no/skills/apier-no-manage-subscriptions.md
- name: apier-no-verify-company
  slug: apier-no-verify-company
  url: https://artifacts.apis.io/apier-no/skills/apier-no-verify-company.md
slug: apier-no
tags:
- Norwegian
- Company Data
- MCP
- Verification
- Norwegian company data
- Signing authority
- AI Agents
- KYBA
website: https://apier.no/
---
