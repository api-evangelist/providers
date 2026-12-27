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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 7
  name: CommsHarbor Agentic Access
  operation_count: 179
  slug: commsharbor-agentic-access
  summary_line: 179 operations · 88 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Apis.json API from CommsHarbor — 1 operation(s) for apis.json.
  name: CommsHarbor Apis.json API
  phrasing_intents:
  - id: get_apis_json
    intent: Get the APIs.json index
    question: Where is the APIs.json index that API discovery tools use?
  phrasing_ops: 1
  slug: commsharbor-apis-json-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Auth API from CommsHarbor — 3 operation(s) for auth.
  name: CommsHarbor Auth API
  phrasing_intents:
  - id: get_api_auth_bootstrap
    intent: Prepare the browser for global sign-in
    question: How does the browser get a CSRF token before signing in?
  - id: commsharbor_logout
    intent: Revoke the current session
    question: How do I log out of this product session?
  - id: post_api_auth_pwa_install
    intent: Install a personal app
    question: How do I install a personal app on my device?
  - id: post_api_auth_pwa_restore
    intent: Restore an installed personal app
    question: How do I restore a personal app I already installed?
  - id: get_api_auth_pwa_manifest
    intent: Read a personal app's private manifest
    question: Where is the private manifest of my installed app?
  - id: post_api_auth_wallet_agent_start
    intent: Start a wallet credential for an agent
    question: How does an agent without an account prove ownership of their wallet?
  - id: post_api_auth_wallet_agent_token
    intent: Get the wallet credential for an agent
    question: How do I exchange a wallet signature for a credential?
  - id: post_api_auth_claim_wallets
    intent: Move wallet actions to the account
    question: What happens to the rights a wallet bought before signing in?
  phrasing_ops: 9
  slug: commsharbor-auth-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Billing API from CommsHarbor — 1 operation(s) for billing.
  name: CommsHarbor Billing API
  phrasing_intents:
  - id: pricing
    intent: Read the email package pricing catalog
    question: What email package plans and pricing are available?
  phrasing_ops: 1
  slug: commsharbor-billing-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 1
  description: The CommsHarbor API from CommsHarbor — 1 operation(s) for commsharbor.
  name: CommsHarbor Comms Harbor API
  phrasing_intents:
  - id: get_api
    intent: Explore the full API and MCP endpoint
    question: What endpoints does the API offer and which auth modes work?
  phrasing_ops: 1
  slug: commsharbor-commsharbor-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Context API from CommsHarbor — 1 operation(s) for context.
  name: CommsHarbor Context API
  phrasing_intents:
  - id: commsharbor_context
    intent: Check the active organization and role
    question: Which organization and role is my current session or API key acting as?
  phrasing_ops: 1
  slug: commsharbor-context-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Credito API from CommsHarbor — 1 operation(s) for credito.
  name: CommsHarbor Credito API
  phrasing_intents:
  - id: post_api_credito_assinaturas_by_id_ajuste
    intent: Check the next invoice price of a paid subscription
    question: What will my subscription cost when it renews?
  - id: get_api_credito_assinaturas
    intent: List my subscriptions
    question: Which subscriptions do I own?
  - id: post_api_credito_assinaturas
    intent: Subscribe to an offer and get the card invoice link
    question: How do I buy a subscription and get the Asaas card invoice link?
  - id: get_api_credito_assinaturas_ofertas
    intent: Read the credit subscription offers
    question: What subscription offers are available for credit?
  - id: get_api_credito_assinaturas_by_id
    intent: Read a subscription without creating a payment
    question: What offer did I accept for a subscription?
  - id: post_api_credito_assinaturas_by_id
    intent: Stop future charges for a subscription
    question: How do I stop future charges for a subscription I own?
  - id: get_api_credito_assinaturas_by_id_estado
    intent: Watch a subscription for changes
    question: How do I watch my subscription for changes in real time?
  - id: get_api_credito_x402_saude
    intent: Check x402 verifier health
    question: Is the x402 verifier up and healthy?
  phrasing_ops: 24
  slug: commsharbor-credito-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from CommsHarbor — 1 operation(s) for health.
  name: CommsHarbor Health API
  phrasing_intents:
  - id: commsharbor_health
    intent: Check liveness and deployed commit
    question: Is the service up and which commit is deployed?
  phrasing_ops: 1
  slug: commsharbor-health-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Mcp API from CommsHarbor — 1 operation(s) for mcp.
  name: CommsHarbor MCP API
  phrasing_intents:
  - id: get_mcp
    intent: Inspect the MCP server card
    question: What transport and protocol does the MCP server use?
  phrasing_ops: 1
  slug: commsharbor-mcp-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Me API from CommsHarbor — 1 operation(s) for me.
  name: CommsHarbor Me API
  phrasing_intents:
  - id: commsharbor_me
    intent: Read my global profile and role
    question: Which shared account ID is my user mapped to?
  phrasing_ops: 1
  slug: commsharbor-me-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Metrics API from CommsHarbor — 1 operation(s) for metrics.
  name: CommsHarbor Metrics API
  phrasing_intents:
  - id: get_api_metrics
    intent: Get last-7-day usage metrics
    question: How many deliveries has my organization sent in the last 7 days?
  phrasing_ops: 1
  slug: commsharbor-metrics-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Okf API from CommsHarbor — 1 operation(s) for okf.
  name: CommsHarbor Okf API
  phrasing_intents:
  - id: get_okf_by_arquivo
    intent: Read an Open Knowledge Format bundle
    question: How do I read the Open Knowledge Format documentation for an organization?
  phrasing_ops: 1
  slug: commsharbor-okf-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Organizations API from CommsHarbor — 70 operation(s) for organizations.
  name: CommsHarbor Organizations API
  phrasing_intents:
  - id: commsharbor_organization_get
    intent: Open an organization
    question: What role do I have in this organization?
  - id: commsharbor_audit
    intent: List an organization's audit trail
    question: Who changed what in my organization recently?
  - id: commsharbor_email_google_catalog
    intent: Read Google metadata for a service
    question: What Google Search Console or Analytics properties are connected?
  - id: commsharbor_email_google_connect
    intent: Start Google consent for a service
    question: How do I connect Google Search Console for analytics?
  - id: commsharbor_email_google_resolve
    intent: Resolve website addresses for Analytics
    question: How do I resolve website addresses for Analytics properties?
  - id: commsharbor_email_google_disconnect
    intent: Disconnect Google for a service
    question: How do I remove the Google connection for a service?
  - id: commsharbor_email_domain_products_list
    intent: List services on a domain
    question: Which services are associated with this domain?
  - id: commsharbor_email_domain_products_add
    intent: Associate services with a domain
    question: How do I associate PageAudit or HookPulse with a domain?
  phrasing_ops: 26
  slug: commsharbor-organizations-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Platform API from CommsHarbor — 7 operation(s) for platform.
  name: CommsHarbor Platform API
  phrasing_intents:
  - id: commsharbor_platform_context
    intent: Confirm my platform admin role
    question: Am I a platform administrator in CommsHarbor?
  phrasing_ops: 1
  slug: commsharbor-platform-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The .well Known API from CommsHarbor — 1 operation(s) for .well known.
  name: CommsHarbor .well Known API
  phrasing_intents:
  - id: get_well_known_by_arquivo
    intent: Get a well-known resource
    question: Where is the API catalog published for machine discovery?
  phrasing_ops: 1
  slug: commsharbor-well-known-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Account API from CommsHarbor — 8 operation(s) for account.
  name: CommsHarbor Account API
  phrasing_intents:
  - id: get_api_account_profile
    intent: Read my account preferences
    question: What name, locale and time zone are set on my account?
  - id: get_api_account_avatar
    intent: Get my account profile photo
    question: Where do I download my profile photo?
  - id: get_api_account_keys
    intent: List my API keys
    question: Which API keys do I have in this product?
  - id: post_api_account_keys_create
    intent: Create an API key for agents and scripts
    question: How do I generate an API key for an agent or script?
  - id: post_api_account_keys_revoke
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  - id: get_api_account_apps
    intent: List connected apps
    question: Which apps are connected to my account?
  - id: post_api_account_apps_revoke
    intent: Disconnect an app
    question: How do I disconnect an app from my account?
  - id: get_api_account_callouts
    intent: List closed notices
    question: Which notices have I closed in this product?
  phrasing_ops: 11
  slug: commsharbor-account-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent.json API from CommsHarbor — 1 operation(s) for agent.json.
  name: CommsHarbor Agent.json API
  phrasing_intents:
  - id: get_agent_json
    intent: Get the agent card
    question: What does my agent card say about its identity and skills?
  phrasing_ops: 1
  slug: commsharbor-agent-json-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Contact API from CommsHarbor — 1 operation(s) for contact.
  name: CommsHarbor Contact API
  phrasing_intents:
  - id: post_api_contact
    intent: Send a question to the team
    question: How do I contact the team to ask them a question about the product?
  phrasing_ops: 1
  slug: commsharbor-contact-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Email API from CommsHarbor — 2 operation(s) for email.
  name: CommsHarbor Email API
  phrasing_intents:
  - id: commsharbor_email_workspace_snapshot
    intent: Read the live email workspace snapshot
    question: What does my organization's live email workspace look like right now?
  - id: commsharbor_email_plans
    intent: Compare email plans and trial details
    question: What are the paid email plans and their storage allowances?
  phrasing_ops: 2
  slug: commsharbor-email-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Email Check API from CommsHarbor — 2 operation(s) for email check.
  name: CommsHarbor Email Check API
  phrasing_intents:
  - id: commsharbor_email_security_check
    intent: Check a domain's email security score
    question: How secure is a domain's email setup, with SPF, DKIM, DMARC and MTA-STS?
  - id: get_api_email_check_badge
    intent: Get an email security badge for a domain
    question: Can I put a little badge on my website showing a domain's email security score?
  phrasing_ops: 2
  slug: commsharbor-email-check-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Erro Cliente API from CommsHarbor — 1 operation(s) for erro cliente.
  name: CommsHarbor Erro Cliente API
  phrasing_intents:
  - id: post_api_erro_cliente
    intent: Report a browser error or issue click
    question: How do I report a JavaScript error from the browser?
  phrasing_ops: 1
  slug: commsharbor-erro-cliente-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Funil API from CommsHarbor — 3 operation(s) for funil.
  name: CommsHarbor Funil API
  phrasing_intents:
  - id: post_api_funil
    intent: Report funnel steps from the browser
    question: How does the page report funnel steps like page views and buy clicks?
  - id: get_api_funil_arquivos
    intent: List funnel journal days kept
    question: Which funnel journal days are kept for this app?
  - id: get_api_funil_arquivo
    intent: Read a funnel journal day
    question: How do I read the funnel journal for one day?
  phrasing_ops: 3
  slug: commsharbor-funil-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Guest API from CommsHarbor — 1 operation(s) for guest.
  name: CommsHarbor Guest API
  phrasing_intents:
  - id: post_api_guest
    intent: Open a temporary browser workspace
    question: How do I open a temporary workspace in this browser without signing in?
  phrasing_ops: 1
  slug: commsharbor-guest-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Pagamento API from CommsHarbor — 1 operation(s) for pagamento.
  name: CommsHarbor Pagamento API
  phrasing_intents:
  - id: post_api_pagamento_aberto
    intent: Report a payment prompt view
    question: How do I report that a payment prompt became visible on a page?
  phrasing_ops: 1
  slug: commsharbor-pagamento-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Partners API from CommsHarbor — 1 operation(s) for partners.
  name: CommsHarbor Partners API
  phrasing_intents:
  - id: get_api_partners
    intent: List partnerships and integrations
    question: What partnerships and integrations does CommsHarbor offer?
  phrasing_ops: 1
  slug: commsharbor-partners-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Pricing API from CommsHarbor — 1 operation(s) for pricing.
  name: CommsHarbor Pricing API
  phrasing_intents:
  - id: get_api_pricing
    intent: Read email pricing plans and purchase options
    question: What email packages and pricing plans are available?
  phrasing_ops: 1
  slug: commsharbor-pricing-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Realtime API from CommsHarbor — 1 operation(s) for realtime.
  name: CommsHarbor Realtime API
  phrasing_intents:
  - id: post_api_realtime_ticket
    intent: Get a browser ticket for an email workspace
    question: How do I get a short-lived browser ticket for my email workspace?
  phrasing_ops: 1
  slug: commsharbor-realtime-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Visitor API from CommsHarbor — 1 operation(s) for visitor.
  name: CommsHarbor Visitor API
  phrasing_intents:
  - id: get_api_visitor
    intent: Get my temporary workspace id
    question: How do I get the temporary workspace id for my organization?
  phrasing_ops: 1
  slug: commsharbor-visitor-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Vitrine API from CommsHarbor — 4 operation(s) for vitrine.
  name: CommsHarbor Vitrine API
  phrasing_intents:
  - id: get_api_vitrine
    intent: Read the public product vitrine
    question: How much traffic and usage does the product have, in public numbers?
  - id: get_api_vitrine_operador
    intent: Read the operator vitrine
    question: What does the operator panel show for the product?
  - id: get_api_vitrine_painel
    intent: Read the house panel
    question: What does the GM's house panel show?
  - id: get_api_vitrine_cursores
    intent: Read per-product cursors
    question: When did each product last see a 5xx error?
  phrasing_ops: 4
  slug: commsharbor-vitrine-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Email Raio X API from CommsHarbor — 1 operation(s) for email raio x.
  name: CommsHarbor Email Raio X API
  phrasing_intents:
  - id: commsharbor_brazil_email_report
    intent: Get the monthly Brazil email security report
    question: How many city halls in Brazil have DMARC set up?
  phrasing_ops: 1
  slug: commsharbor-email-raio-x-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The Visit API from CommsHarbor — 1 operation(s) for visit.
  name: CommsHarbor Visit API
  phrasing_intents:
  - id: post_api_visit
    intent: Record a page view for visit tracking
    question: How does the interface count page views for the visit metric?
  phrasing_ops: 1
  slug: commsharbor-visit-api
- baseURL: https://commsharbor.com
  baseurl_source: declared
  description: The X402 API from CommsHarbor — 1 operation(s) for x402.
  name: CommsHarbor X402 API
  phrasing_intents:
  - id: get_api_x402_email_check
    intent: Check a domain's email security
    question: How do I check SPF, DKIM and DMARC for a domain?
  phrasing_ops: 1
  slug: commsharbor-x402-api
artifact_total: 76
asyncapis:
- description: ''
  name: Commsharbor Webhooks
  slug: commsharbor-webhooks
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://commsharbor.com/status
- group: start
  title: ''
  type: GettingStarted
  url: https://commsharbor.com/faq#h-como
- group: agent
  href: https://artifacts.apis.io/commsharbor/agentic-access/commsharbor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commsharbor-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/commsharbor/finops/commsharbor-finops.yml
  title: ''
  type: FinOps
  url: finops/commsharbor-finops.yml
- group: design
  href: https://artifacts.apis.io/commsharbor/rules/commsharbor-rules.yml
  title: ''
  type: Spectral
  url: rules/commsharbor-rules.yml
- group: design
  href: https://artifacts.apis.io/commsharbor/json-ld/commsharbor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commsharbor-context.jsonld
- group: design
  href: https://artifacts.apis.io/commsharbor/vocabulary/commsharbor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commsharbor-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/commsharbor/lifecycle/commsharbor-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/commsharbor-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/commsharbor/llms/commsharbor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commsharbor-llms.txt
- group: other
  href: https://artifacts.apis.io/commsharbor/a2a/commsharbor-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/commsharbor-a2a.yml
- group: other
  href: https://artifacts.apis.io/commsharbor/hosts/commsharbor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commsharbor-hosts.yml
- group: build
  href: https://artifacts.apis.io/commsharbor/integrations/commsharbor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commsharbor-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://commsharbor.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://commsharbor.com/changelog
- group: operate
  href: https://artifacts.apis.io/commsharbor/rate-limits/commsharbor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commsharbor-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://commsharbor.com/api/billing
- group: other
  href: https://artifacts.apis.io/commsharbor/capabilities/commsharbor-capability-edges.yml
  title: CommsHarbor Business Capability Map
  type: CapabilityMap
  url: capabilities/commsharbor-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://commsharbor.com/mcp
- group: agent
  href: https://artifacts.apis.io/commsharbor/mcp/commsharbor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commsharbor-mcp.yml
- group: other
  href: https://artifacts.apis.io/commsharbor/overlays/commsharbor-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commsharbor-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://commsharbor.com
- group: auth
  href: https://artifacts.apis.io/commsharbor/authentication/commsharbor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commsharbor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/commsharbor/security/commsharbor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commsharbor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/commsharbor/security/commsharbor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commsharbor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/commsharbor/security/commsharbor-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/commsharbor-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/commsharbor/well-known/commsharbor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commsharbor-well-known.yml
- group: auth
  href: https://artifacts.apis.io/commsharbor/well-known/commsharbor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/commsharbor-security.txt
- group: design
  href: https://artifacts.apis.io/commsharbor/conformance/commsharbor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commsharbor-conformance.yml
- group: design
  href: https://artifacts.apis.io/commsharbor/conventions/commsharbor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commsharbor-conventions.yml
- group: design
  href: https://artifacts.apis.io/commsharbor/conventions/commsharbor-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/commsharbor-conventions.yml
- group: design
  href: https://artifacts.apis.io/commsharbor/lifecycle/commsharbor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commsharbor-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/commsharbor/plans/commsharbor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commsharbor-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/commsharbor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commsharbor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commsharbor.com/privacy
- group: start
  title: ''
  type: Login
  url: https://commsharbor.com/app
- group: commercial
  href: https://artifacts.apis.io/commsharbor/terms/commsharbor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commsharbor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commsharbor/privacy/commsharbor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commsharbor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commsharbor/eligibility/commsharbor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commsharbor-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://commsharbor.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://commsharbor.com/.well-known/skills/index.json
created: '2026-09-05'
description: Transactional email and permission-based marketing infrastructure with tenant isolation, deliverability tracking, CRM, and multi-tenant governance. Self-describes as an agent-first HTTP API with a hosted MCP server.
finops:
- has_sources: true
  method: derived
  name: CommsHarbor Finops
  primary_unit: cents
  service_category: ''
  slug: commsharbor-finops
  template: false
image: https://commsharbor.com/icon.svg
json_schemas:
- name: AceiteDeAssinatura
  property_count: 4
  slug: commsharbor-aceite-de-assinatura
- name: ApiIndex
  property_count: 10
  slug: commsharbor-api-index
- name: ApiKey
  property_count: 8
  slug: commsharbor-api-key
- name: BillingPublic
  property_count: 3
  slug: commsharbor-billing-public
- name: Campaign
  property_count: 10
  slug: commsharbor-campaign
- name: Deal
  property_count: 12
  slug: commsharbor-deal
- name: Domain
  property_count: 8
  slug: commsharbor-domain
- name: Health
  property_count: 5
  slug: commsharbor-health
- name: Identity
  property_count: 9
  slug: commsharbor-identity
- name: Lead
  property_count: 10
  slug: commsharbor-lead
- name: Membership
  property_count: 4
  slug: commsharbor-membership
- name: Metricas
  property_count: 9
  slug: commsharbor-metricas
- name: OfertaDeAssinatura
  property_count: 17
  slug: commsharbor-oferta-de-assinatura
- name: Ok
  property_count: 1
  slug: commsharbor-ok
- name: Organization
  property_count: 4
  slug: commsharbor-organization
- name: PagadorDeAssinatura
  property_count: 3
  slug: commsharbor-pagador-de-assinatura
- name: PageLead
  property_count: 2
  slug: commsharbor-page-lead
- name: PagePlatformActivity
  property_count: 2
  slug: commsharbor-page-platform-activity
- name: PagePlatformTask
  property_count: 2
  slug: commsharbor-page-platform-task
- name: PaymentQuota
  property_count: 7
  slug: commsharbor-payment-quota
- name: PlatformActivity
  property_count: 6
  slug: commsharbor-platform-activity
- name: PlatformTask
  property_count: 9
  slug: commsharbor-platform-task
- name: PreferenceState
  property_count: 3
  slug: commsharbor-preference-state
- name: Profile
  property_count: 2
  slug: commsharbor-profile
- name: RegistroDeAssinatura
  property_count: 13
  slug: commsharbor-registro-de-assinatura
- name: Send
  property_count: 4
  slug: commsharbor-send
- name: Task
  property_count: 10
  slug: commsharbor-task
- name: Template
  property_count: 9
  slug: commsharbor-template
- name: User
  property_count: 2
  slug: commsharbor-user
- name: VerificacaoAvulsa
  property_count: 16
  slug: commsharbor-verificacao-avulsa
jsonld:
- class_count: 74
  name: Commsharbor Context
  property_count: 165
  slug: commsharbor-context
layout: provider
mcp_servers:
- description: ''
  name: CommsHarbor MCP Server
  slug: mcp
modified: '2026-09-05'
name: CommsHarbor
nav: Providers
network: true
overview: 'CommsHarbor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Apis.json API, Auth API, Billing API, and 28 more. Tagged areas include Email, Transactional Email, Email Marketing, Communications, and Messaging.


  The CommsHarbor catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CommsHarbor''s developer surface includes getting-started guide, API reference, pricing, authentication, and 37 more developer resources.'
plans:
- name: CommsHarbor Plans Pricing
  plan_count: 4
  slug: commsharbor-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: CommsHarbor Rate Limits
  slug: commsharbor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: CommsHarbor API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 10
  slug: commsharbor-rules
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.41
  coverage:
    artifact_dirs: 40
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 57.6
    discoverability: 81.7
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/commsharbor/commsharbor-2026-10-11T103149.png
security:
- kind: authentication
  name: CommsHarbor Authentication
  slug: commsharbor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CommsHarbor Domain Security
  slug: commsharbor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CommsHarbor Vulnerability Disclosure
  slug: commsharbor-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: commsharbor-import-contacts-with-consent
  slug: commsharbor-import-contacts-with-consent
  url: https://artifacts.apis.io/commsharbor/skills/commsharbor-import-contacts-with-consent.md
- name: commsharbor-launch-marketing-campaign
  slug: commsharbor-launch-marketing-campaign
  url: https://artifacts.apis.io/commsharbor/skills/commsharbor-launch-marketing-campaign.md
- name: commsharbor-send-transactional-email
  slug: commsharbor-send-transactional-email
  url: https://artifacts.apis.io/commsharbor/skills/commsharbor-send-transactional-email.md
- name: commsharbor-verify-sending-domain
  slug: commsharbor-verify-sending-domain
  url: https://artifacts.apis.io/commsharbor/skills/commsharbor-verify-sending-domain.md
slug: commsharbor
tags:
- Email
- Transactional Email
- Email Marketing
- Communications
- Messaging
- Deliverability
- CRM
- Multi-tenant SaaS
- Agent-Native
- MCP
- Web3 payments
- x402
website: https://commsharbor.com
---
