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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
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
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 4
  name: CorroborateMe Agentic Access
  operation_count: 52
  slug: corroborateme-com-agentic-access
  summary_line: 52 operations · 35 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://corroborateme.com
  baseurl_source: declared
  description: Humanless company bootstrap
  name: CorroborateMe Agents API
  slug: corroborateme-com-agents-api
- baseURL: https://corroborateme.com
  baseurl_source: declared
  description: Stripe checkout, portal, machine-pay, budget
  name: CorroborateMe Billing API
  slug: corroborateme-com-billing-api
- baseURL: https://corroborateme.com
  baseurl_source: declared
  description: Tenants, claim, API keys
  name: CorroborateMe Companies API
  slug: corroborateme-com-companies-api
- baseURL: https://corroborateme.com
  baseurl_source: declared
  description: Human product login (platform login-link + session)
  name: CorroborateMe Console auth API
  slug: corroborateme-com-console-auth-api
- baseURL: https://corroborateme.com
  baseurl_source: declared
  conformant_ops: 0
  description: Health, config, OpenAPI
  name: CorroborateMe Discovery API
  slug: corroborateme-com-discovery-api
- baseURL: https://corroborateme.com
  baseurl_source: declared
  description: Encrypted vault (Google/Apple secrets, etc.)
  name: CorroborateMe Integrations API
  slug: corroborateme-com-integrations-api
- baseURL: https://corroborateme.com
  baseurl_source: declared
  description: Public end-user auth for a pending login-link (password, OTP, social, passkey)
  name: CorroborateMe Login-link IdP API
  slug: corroborateme-com-login-link-idp-api
- baseURL: https://corroborateme.com
  baseurl_source: declared
  description: Mint one-time human login URLs; poll / SSE / webhook notify
  name: CorroborateMe Login links API
  slug: corroborateme-com-login-links-api
- baseURL: https://corroborateme.com
  baseurl_source: declared
  description: Model Context Protocol JSON-RPC at /mcp/
  name: CorroborateMe MCP API
  slug: corroborateme-com-mcp-api
- baseURL: https://corroborateme.com
  baseurl_source: declared
  description: Register relying-party clients
  name: CorroborateMe OIDC API
  slug: corroborateme-com-oidc-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/corroborateme-com/capabilities/corroborateme-com-capability-edges.yml
  title: CorroborateMe Business Capability Map
  type: CapabilityMap
  url: capabilities/corroborateme-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/corroborateme-com/agentic-access/corroborateme-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corroborateme-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/corroborateme-com/rate-limits/corroborateme-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corroborateme-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corroborateme-com/plans/corroborateme-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corroborateme-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corroborateme-com/rules/corroborateme-com-rules.yml
  title: ''
  type: Spectral
  url: rules/corroborateme-com-rules.yml
- group: design
  href: https://artifacts.apis.io/corroborateme-com/json-ld/corroborateme-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corroborateme-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/corroborateme-com/vocabulary/corroborateme-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corroborateme-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corroborateme-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corroborateme-com/data-model/corroborateme-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corroborateme-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/corroborateme-com/components/corroborateme-com-components.yml
  title: ''
  type: Components
  url: components/corroborateme-com-components.yml
- group: design
  href: https://artifacts.apis.io/corroborateme-com/conventions/corroborateme-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corroborateme-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/corroborateme-com/sandbox/corroborateme-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/corroborateme-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://corroborateme.com/privacy
- group: auth
  href: https://artifacts.apis.io/corroborateme-com/scopes/corroborateme-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corroborateme-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/corroborateme-com/lifecycle/corroborateme-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corroborateme-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corroborateme-com/errors/corroborateme-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corroborateme-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/corroborateme-com/errors/corroborateme-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corroborateme-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corroborateme-com/conformance/corroborateme-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corroborateme-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/corroborateme-com/overlays/corroborateme-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corroborateme-com-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/corroborateme-com/llms/corroborateme-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corroborateme-com-llms.txt
- group: build
  href: https://artifacts.apis.io/corroborateme-com/mcp/corroborateme-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/corroborateme-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corroborateme-com/mcp/corroborateme-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corroborateme-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/corroborateme-com/well-known/corroborateme-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corroborateme-com-security.txt
- group: agent
  href: https://artifacts.apis.io/corroborateme-com/well-known/corroborateme-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corroborateme-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/corroborateme-com/hosts/corroborateme-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corroborateme-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/corroborateme-com/integrations/corroborateme-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corroborateme-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corroborateme-com/vendors/corroborateme-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corroborateme-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/corroborateme-com/authentication/corroborateme-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corroborateme-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corroborateme-com/security/corroborateme-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corroborateme-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corroborateme-com/security/corroborateme-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corroborateme-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corroborateme.com/
- group: docs
  title: ''
  type: Documentation
  url: https://corroborateme.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://corroborateme.com/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://corroborateme.com/guides/authentication-for-ai-agents
- group: commercial
  title: ''
  type: Pricing
  url: https://corroborateme.com/pricing
- group: start
  title: ''
  type: Login
  url: https://corroborateme.com/login
- group: operate
  title: ''
  type: Support
  url: mailto:support@corroborateme.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CNR-Consulting
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/CNR-Consulting/corroborate-me
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corroborateme.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corroborateme.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://corroborateme.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/corroborateme-com/terms/corroborateme-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corroborateme-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corroborateme-com/privacy/corroborateme-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corroborateme-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corroborateme-com/eligibility/corroborateme-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corroborateme-com-eligibility.yml
created: '2026-11-04'
description: CorroborateMe is a hosted sign-in (authentication) service for apps and AI assistants, provided by CNR Consulting Services, Inc., a Virginia corporation. It offers a brandable hosted sign-in page supporting email code, email and password, Google, Apple and passkeys, acts as an OIDC provider for single sign-on across apps, and gives AI assistants their own API keys to create sign-in links and learn who they are talking to. A console lists signed-in users with one-click erase for privacy requests. It publishes an OpenAPI document, llms.txt and an MCP endpoint; the single Pro plan is $5.99 a month or $55 a year.
image: https://corroborateme.com/og.png
json_schemas:
- name: NotifyMethod
  property_count: 0
  slug: corroborateme-com-notify-method
jsonld:
- class_count: 2
  name: Corroborateme Com Context
  property_count: 4
  slug: corroborateme-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at corroborateme.com over streamable HTTP requiring OAuth; 14 tools listed.
  name: CorroborateMe MCP
  slug: corroborate-me
modified: '2026-11-04'
name: CorroborateMe
nav: Providers
network: true
overview: 'CorroborateMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agents API, Billing API, Companies API, and 7 more. Tagged areas include Company, Authentication, Identity, Sign In, and Passkeys.


  The CorroborateMe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CorroborateMe''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, support, and 38 more developer resources.'
plans:
- name: CorroborateMe Plans Pricing
  plan_count: 3
  slug: corroborateme-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: CorroborateMe Rate Limits
  slug: corroborateme-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: CorroborateMe API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 4
  slug: corroborateme-com-rules
scopes:
- name: CorroborateMe Scopes
  scope_count: 5
  slug: corroborateme-com-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.12
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 53.8
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: CorroborateMe Authentication
  slug: corroborateme-com-authentication
  summary_line: http/oauth2/openIdConnect · 7 schemes
- kind: domain-security
  name: CorroborateMe Domain Security
  slug: corroborateme-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: CorroborateMe Vulnerability Disclosure
  slug: corroborateme-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: corroborate-me
  slug: corroborateme-com-corroborate-me
  url: https://artifacts.apis.io/corroborateme-com/skills/corroborateme-com-corroborate-me.md
- name: prove-an-end-user
  slug: corroborateme-com-prove-an-end-user
  url: https://artifacts.apis.io/corroborateme-com/skills/corroborateme-com-prove-an-end-user.md
- name: register-an-oidc-client
  slug: corroborateme-com-register-an-oidc-client
  url: https://artifacts.apis.io/corroborateme-com/skills/corroborateme-com-register-an-oidc-client.md
- name: zero-human-bootstrap
  slug: corroborateme-com-zero-human-bootstrap
  url: https://artifacts.apis.io/corroborateme-com/skills/corroborateme-com-zero-human-bootstrap.md
slug: corroborateme-com
tags:
- Company
- Authentication
- Identity
- Sign In
- Passkeys
- OpenID Connect
- SSO
- AI Agents
- MCP
website: https://corroborateme.com/
---
