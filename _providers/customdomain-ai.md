---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 8
  name: CustomDomain Agentic Access
  operation_count: 175
  slug: customdomain-ai-agentic-access
  summary_line: 175 operations · 101 acting · 8 human-in-the-loop
api_count: 1
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP at https://mcp.customdomain.ai/mcp) exposing twenty-three documented tools for AI agents to search, connect and manage domains, with API key or sc
  name: CustomDomain MCP Server
  slug: mcp-server
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: AI assistants acting for a workspace. An agent registers, a person approves what it may do in the console, and it works with a short lived token until the grant is revoked. The hosted MCP server accep
  name: CustomDomain Agents API
  slug: customdomain-ai-agents-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: The tenant's connect funnel, connection outcomes, and the traffic its domains receive at the edge.
  name: CustomDomain Analytics API
  slug: customdomain-ai-analytics-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: Applications and their long-lived API keys.
  name: CustomDomain Applications API
  slug: customdomain-ai-applications-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Plans, metered usage, the subscription (trial, grace, invoices), checkout, and the billing portal.
  name: CustomDomain Billing API
  slug: customdomain-ai-billing-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: Sign in to a DNS provider that offers no sign in of its own, inside a temporary browser, with the customer present. The customer types their own password into the provider's real page; CustomDomain™ n
  name: CustomDomain Cloud browser API
  slug: customdomain-ai-cloud-browser-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: The Connect API from CustomDomain — 1 operation(s) for connect.
  name: CustomDomain Connect API
  slug: customdomain-ai-connect-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: The connect pipeline for one customer domain, across all four rails.
  name: CustomDomain Connections API
  slug: customdomain-ai-connections-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: Read-only domain / DNS-provider feature detection.
  name: CustomDomain Domains API
  slug: customdomain-ai-domains-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  conformant_ops: 0
  description: RBAC reference matrix and the audit log.
  name: CustomDomain Enterprise API
  slug: customdomain-ai-enterprise-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: CustomDomain™ hosts a domain's whole zone after the user points its nameservers at us once, and writes every record from then on.
  name: CustomDomain Managed DNS API
  slug: customdomain-ai-managed-dns-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: 'Multi-user tenancy: invites, roles, and membership.'
  name: CustomDomain Members API
  slug: customdomain-ai-members-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Public service discovery and capability advertisement.
  name: CustomDomain Meta API
  slug: customdomain-ai-meta-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: Checking declared records against live public DNS (drift).
  name: CustomDomain Monitor API
  slug: customdomain-ai-monitor-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: Move an end user's nameservers to the platform's DNS host, with their consent, and back. Per application, with analytics.
  name: CustomDomain Nameservers API
  slug: customdomain-ai-nameservers-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: 'The edge reverse-proxy for a connection: origin, apex↔www redirect, and root-path serving.'
  name: CustomDomain Power API
  slug: customdomain-ai-power-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: DNS provider and registrar keys a workspace connects once, with one time or continuous access, for some or all of the account's domains.
  name: CustomDomain Provider accounts API
  slug: customdomain-ai-provider-accounts-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The DNS-provider capability catalog and parity census.
  name: CustomDomain Providers API
  slug: customdomain-ai-providers-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: Domain search, quote, and purchase (Sell).
  name: CustomDomain Registrar API
  slug: customdomain-ai-registrar-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: 'Edge-managed TLS certificates (SSL) for connected domains: issue, renew, import, deprovision.'
  name: CustomDomain Secure API
  slug: customdomain-ai-secure-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: Forward-to-a-colleague share links that resume a connect flow from a server-side prefill.
  name: CustomDomain Sharing API
  slug: customdomain-ai-sharing-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  conformant_ops: 0
  description: One-click setup service templates and apply-URL building.
  name: CustomDomain Templates API
  slug: customdomain-ai-templates-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: 'Operator provisioning: tenants and one-call signup.'
  name: CustomDomain Tenancy API
  slug: customdomain-ai-tenancy-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: Minting short-lived widget JWTs for the browser.
  name: CustomDomain Tokens API
  slug: customdomain-ai-tokens-api
- baseURL: https://api.customdomain.ai/v1
  baseurl_source: declared
  description: Registering receivers and inspecting delivery attempts.
  name: CustomDomain Webhooks API
  slug: customdomain-ai-webhooks-api
artifact_total: 83
common:
- group: other
  href: https://artifacts.apis.io/customdomain-ai/capabilities/customdomain-ai-capability-edges.yml
  title: CustomDomain Business Capability Map
  type: CapabilityMap
  url: capabilities/customdomain-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/customdomain-ai/agentic-access/customdomain-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/customdomain-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/customdomain-ai/rate-limits/customdomain-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/customdomain-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/customdomain-ai/plans/customdomain-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/customdomain-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/rules/customdomain-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/customdomain-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/json-ld/customdomain-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/customdomain-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/customdomain-ai/vocabulary/customdomain-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/customdomain-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/customdomain-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/data-model/customdomain-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/customdomain-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/components/customdomain-ai-components.yml
  title: ''
  type: Components
  url: components/customdomain-ai-components.yml
- group: operate
  href: https://artifacts.apis.io/customdomain-ai/changelog/customdomain-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/customdomain-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/conventions/customdomain-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/customdomain-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/conventions/customdomain-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/customdomain-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/customdomain-ai/sandbox/customdomain-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/customdomain-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/customdomain-ai/security/customdomain-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/customdomain-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/lifecycle/customdomain-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/customdomain-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/errors/customdomain-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/customdomain-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/errors/customdomain-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/customdomain-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/customdomain-ai/conformance/customdomain-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/customdomain-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/customdomain-ai/overlays/customdomain-ai-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customdomain-ai-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/customdomain-ai/llms/customdomain-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/customdomain-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/customdomain-ai/mcp/customdomain-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/customdomain-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/customdomain-ai/mcp/customdomain-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/customdomain-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/customdomain-ai/well-known/customdomain-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/customdomain-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/customdomain-ai/well-known/customdomain-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/customdomain-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/customdomain-ai/well-known/customdomain-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/customdomain-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/customdomain-ai/hosts/customdomain-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/customdomain-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/customdomain-ai/integrations/customdomain-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/customdomain-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/customdomain-ai/vendors/customdomain-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/customdomain-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/customdomain-ai/packages/customdomain-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/customdomain-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/customdomain-ai/packages/customdomain-ai-packages.yml
  title: ''
  type: Packages
  url: packages/customdomain-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/customdomain-ai/scopes/customdomain-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/customdomain-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/customdomain-ai/authentication/customdomain-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/customdomain-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/customdomain-ai/security/customdomain-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/customdomain-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/customdomain-ai/security/customdomain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customdomain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://customdomain.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.customdomain.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.customdomain.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.customdomain.ai/docs/getting-started/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.customdomain.ai/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://customdomain.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://customdomain.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.customdomain.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CUSTOM-DOMAIN-APP
- group: start
  title: ''
  type: SignUp
  url: https://app.customdomain.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.customdomain.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.customdomain.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://customdomain.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/customdomain-ai/terms/customdomain-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/customdomain-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/customdomain-ai/privacy/customdomain-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/customdomain-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/customdomain-ai/eligibility/customdomain-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/customdomain-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/customdomain-ai/data-license/customdomain-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/customdomain-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/custom-domain-app/customdomain-mcp
created: '2026-11-04'
description: 'CustomDomain (customdomain.ai, styled CustomDomain™) provides custom-domain onboarding for SaaS platforms whose customers bring their own domain: it detects the customer''s DNS provider and auto-configures records across 25+ DNS hosts (or shows them), issues SSL automatically, and runs an edge proxy that serves the traffic. It offers a REST API with webhooks, a drop-in connect widget and SDK, and an MCP server so AI agents can connect domains, aimed at site builders, e-commerce platforms, creator tools and agencies.'
image: https://customdomain.ai/web/image/13802
json_schemas:
- name: AgentClientRegistration
  property_count: 5
  slug: customdomain-ai-agent-client-registration
- name: AgentClient
  property_count: 7
  slug: customdomain-ai-agent-client
- name: AgentConsentApproval
  property_count: 9
  slug: customdomain-ai-agent-consent-approval
- name: AgentConsentRequest
  property_count: 13
  slug: customdomain-ai-agent-consent-request
- name: AgentTokenRequest
  property_count: 7
  slug: customdomain-ai-agent-token-request
- name: AgentTokenResponse
  property_count: 5
  slug: customdomain-ai-agent-token-response
- name: ApiKey
  property_count: 10
  slug: customdomain-ai-api-key
- name: ApplicationDefaultOrigin
  property_count: 3
  slug: customdomain-ai-application-default-origin
- name: Application
  property_count: 11
  slug: customdomain-ai-application
- name: BillingNotice
  property_count: 18
  slug: customdomain-ai-billing-notice
- name: BillingStanding
  property_count: 11
  slug: customdomain-ai-billing-standing
- name: BillingState
  property_count: 0
  slug: customdomain-ai-billing-state
- name: BillingStatus
  property_count: 30
  slug: customdomain-ai-billing-status
- name: BrowserSessionView
  property_count: 33
  slug: customdomain-ai-browser-session-view
- name: Certificate
  property_count: 11
  slug: customdomain-ai-certificate
- name: CheckoutSession
  property_count: 4
  slug: customdomain-ai-checkout-session
- name: ConnectAnalytics
  property_count: 8
  slug: customdomain-ai-connect-analytics
- name: ConnectTargetView
  property_count: 6
  slug: customdomain-ai-connect-target-view
- name: Connection
  property_count: 32
  slug: customdomain-ai-connection
- name: DefaultApiKey
  property_count: 4
  slug: customdomain-ai-default-api-key
- name: DomainCheck
  property_count: 39
  slug: customdomain-ai-domain-check
- name: Eligibility
  property_count: 3
  slug: customdomain-ai-eligibility
- name: EmailSenderInput
  property_count: 9
  slug: customdomain-ai-email-sender-input
- name: EmailSender
  property_count: 14
  slug: customdomain-ai-email-sender
- name: Environment
  property_count: 0
  slug: customdomain-ai-environment
- name: InvitePreview
  property_count: 9
  slug: customdomain-ai-invite-preview
- name: ManagedDNSRecordsRequest
  property_count: 2
  slug: customdomain-ai-managed-dnsrecords-request
- name: ManagedDNSView
  property_count: 9
  slug: customdomain-ai-managed-dnsview
- name: Member
  property_count: 13
  slug: customdomain-ai-member
- name: MonitorView
  property_count: 20
  slug: customdomain-ai-monitor-view
- name: NameserverMigration
  property_count: 45
  slug: customdomain-ai-nameserver-migration
- name: NameserverTarget
  property_count: 4
  slug: customdomain-ai-nameserver-target
- name: Plan
  property_count: 13
  slug: customdomain-ai-plan
- name: PowerConfigInput
  property_count: 4
  slug: customdomain-ai-power-config-input
- name: PowerConfig
  property_count: 7
  slug: customdomain-ai-power-config
- name: ProviderAccount
  property_count: 31
  slug: customdomain-ai-provider-account
- name: ProviderInfo
  property_count: 4
  slug: customdomain-ai-provider-info
- name: Role
  property_count: 0
  slug: customdomain-ai-role
- name: SellOrder
  property_count: 3
  slug: customdomain-ai-sell-order
- name: SellOrderView
  property_count: 9
  slug: customdomain-ai-sell-order-view
- name: Tenant
  property_count: 3
  slug: customdomain-ai-tenant
- name: Usage
  property_count: 16
  slug: customdomain-ai-usage
- name: WebhookDelivery
  property_count: 12
  slug: customdomain-ai-webhook-delivery
- name: WebhookEndpoint
  property_count: 6
  slug: customdomain-ai-webhook-endpoint
jsonld:
- class_count: 120
  name: Customdomain Ai Context
  property_count: 544
  slug: customdomain-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.customdomain.ai over streamable HTTP requiring OAuth; 23 tools listed.
  name: CustomDomain MCP Server
  slug: customdomain-mcp
modified: '2026-11-04'
name: CustomDomain
nav: Providers
network: true
overview: 'CustomDomain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Agents API, Analytics API, Applications API, and 22 more. Tagged areas include Company, Custom Domains, DNS, SSL, and Edge Proxy.


  The CustomDomain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CustomDomain''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 46 more developer resources.'
plans:
- name: CustomDomain Plans Pricing
  plan_count: 5
  slug: customdomain-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: CustomDomain Rate Limits
  slug: customdomain-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: CustomDomain API Rules
  rule_count: 70
  severity_counts:
    error: 46
    hint: 0
    info: 9
    warn: 15
  slug: customdomain-ai-rules
scopes:
- name: CustomDomain Scopes
  scope_count: 4
  slug: customdomain-ai-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 65.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.26
  coverage:
    artifact_dirs: 38
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 69.6
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 74.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: CustomDomain Authentication
  slug: customdomain-ai-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: CustomDomain Domain Security
  slug: customdomain-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CustomDomain Vulnerability Disclosure
  slug: customdomain-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: buy-a-domain
  slug: customdomain-ai-buy-a-domain
  url: https://artifacts.apis.io/customdomain-ai/skills/customdomain-ai-buy-a-domain.md
- name: connect-a-customer-domain
  slug: customdomain-ai-connect-a-customer-domain
  url: https://artifacts.apis.io/customdomain-ai/skills/customdomain-ai-connect-a-customer-domain.md
- name: customdomain
  slug: customdomain-ai-customdomain-provider-skill
  url: https://artifacts.apis.io/customdomain-ai/skills/customdomain-ai-customdomain-provider-skill.md
- name: diagnose-and-repair-a-connection
  slug: customdomain-ai-diagnose-and-repair-a-connection
  url: https://artifacts.apis.io/customdomain-ai/skills/customdomain-ai-diagnose-and-repair-a-connection.md
slug: customdomain-ai
tags:
- Company
- Custom Domains
- DNS
- SSL
- Edge Proxy
- SaaS Infrastructure
- White Label
- MCP
website: https://customdomain.ai/
---
