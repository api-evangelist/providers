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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 81.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 5
  name: BillDog Agentic Access
  operation_count: 137
  slug: billdog-io-agentic-access
  summary_line: 137 operations · 98 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: SDK remote configuration, renderer versions, API key validation, and health checks
  name: BillDog Admin API
  slug: billdog-io-admin-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Public BI connector and analytics query endpoints
  name: BillDog Analytics API
  slug: billdog-io-analytics-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Account API from BillDog, for auth account.
  name: BillDog Auth Account API
  slug: billdog-io-auth-account-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: 'Operator surfaces: project auth settings, SSO connections, SCIM tokens, JWT templates, signing keys, user import and impersonation. These take an operator session or a project **secret** key — never a'
  name: BillDog Auth Admin API
  slug: billdog-io-auth-admin-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: BillDog Auth — sign-in, sessions, second factors, passkeys and organizations. Called with a project **public** key; the key's prefix selects the environment. Every endpoint answers `403 ACCESS_DENIED`
  name: BillDog Auth API
  slug: billdog-io-auth-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Attempt API from BillDog, for auth attempt.
  name: BillDog Auth Attempt API
  slug: billdog-io-auth-attempt-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Config API from BillDog, for auth config.
  name: BillDog Auth Config API
  slug: billdog-io-auth-config-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Impersonate API from BillDog, for auth impersonate.
  name: BillDog Auth Impersonate API
  slug: billdog-io-auth-impersonate-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Import API from BillDog, for auth import.
  name: BillDog Auth Import API
  slug: billdog-io-auth-import-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Introspect API from BillDog, for auth introspect.
  name: BillDog Auth Introspect API
  slug: billdog-io-auth-introspect-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Jwks API from BillDog, for auth jwks.
  name: BillDog Auth Jwks API
  slug: billdog-io-auth-jwks-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Oauth Bounce API from BillDog, for auth oauth bounce.
  name: BillDog Auth Oauth Bounce API
  slug: billdog-io-auth-oauth-bounce-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Oauth Callback API from BillDog, for auth oauth callback.
  name: BillDog Auth Oauth Callback API
  slug: billdog-io-auth-oauth-callback-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Oauth Start API from BillDog, for auth oauth start.
  name: BillDog Auth Oauth Start API
  slug: billdog-io-auth-oauth-start-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Oauth Verify API from BillDog, for auth oauth verify.
  name: BillDog Auth Oauth Verify API
  slug: billdog-io-auth-oauth-verify-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Org API from BillDog, for auth org.
  name: BillDog Auth Org API
  slug: billdog-io-auth-org-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Passkey API from BillDog, for auth passkey.
  name: BillDog Auth Passkey API
  slug: billdog-io-auth-passkey-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Prepare API from BillDog, for auth prepare.
  name: BillDog Auth Prepare API
  slug: billdog-io-auth-prepare-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Provision Keys API from BillDog, for auth provision keys.
  name: BillDog Auth Provision Keys API
  slug: billdog-io-auth-provision-keys-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Revoke API from BillDog, for auth revoke.
  name: BillDog Auth Revoke API
  slug: billdog-io-auth-revoke-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Sessions API from BillDog, for auth sessions.
  name: BillDog Auth Sessions API
  slug: billdog-io-auth-sessions-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Set Password API from BillDog, for auth set password.
  name: BillDog Auth Set Password API
  slug: billdog-io-auth-set-password-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Sign Up API from BillDog, for auth sign up.
  name: BillDog Auth Sign Up API
  slug: billdog-io-auth-sign-up-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Sso Acs API from BillDog, for auth sso acs.
  name: BillDog Auth Sso Acs API
  slug: billdog-io-auth-sso-acs-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Sso Callback API from BillDog, for auth sso callback.
  name: BillDog Auth Sso Callback API
  slug: billdog-io-auth-sso-callback-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Sso Start API from BillDog, for auth sso start.
  name: BillDog Auth Sso Start API
  slug: billdog-io-auth-sso-start-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth Token API from BillDog, for auth token.
  name: BillDog Auth Token API
  slug: billdog-io-auth-token-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Auth User Factors API from BillDog, for auth user factors.
  name: BillDog Auth User Factors API
  slug: billdog-io-auth-user-factors-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Customer billing portal session management
  name: BillDog Billing API
  slug: billdog-io-billing-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Create Stripe Portal Session API from BillDog, for create stripe portal session.
  name: BillDog Create Stripe Portal Session API
  slug: billdog-io-create-stripe-portal-session-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Customer profiles, entitlements, virtual currency, properties, and access checks
  name: BillDog Customer API
  slug: billdog-io-customer-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Push notification device token registration and device identity management
  name: BillDog Devices API
  slug: billdog-io-devices-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Product analytics event ingestion, error tracking, LLM traces, and sourcemaps
  name: BillDog Events API
  slug: billdog-io-events-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: A/B experiment assignment, variables, and conversion tracking
  name: BillDog Experiments API
  slug: billdog-io-experiments-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Feature flag evaluation and local-evaluation flag definitions
  name: BillDog Feature Flags API
  slug: billdog-io-feature-flags-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Customer feedback and support ticket submission
  name: BillDog Feedback API
  slug: billdog-io-feedback-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Functions API from BillDog, for functions.
  name: BillDog Functions API
  slug: billdog-io-functions-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Health Check API from BillDog, for health check.
  name: BillDog Health Check API
  slug: billdog-io-health-check-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Ingest Events API from BillDog, for ingest events.
  name: BillDog Ingest Events API
  slug: billdog-io-ingest-events-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Manage Auth Settings API from BillDog, for manage auth settings.
  name: BillDog Manage Auth Settings API
  slug: billdog-io-manage-auth-settings-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Manage Jwt Templates API from BillDog, for manage jwt templates.
  name: BillDog Manage Jwt Templates API
  slug: billdog-io-manage-jwt-templates-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Subscription and local notification status updates
  name: BillDog Notifications API
  slug: billdog-io-notifications-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Offering and package management and retrieval
  name: BillDog Offerings API
  slug: billdog-io-offerings-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Paywall configuration, rendering, actions, and versioning
  name: BillDog Paywalls API
  slug: billdog-io-paywalls-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Placement resolution for hosted and headless paywall delivery
  name: BillDog Placements API
  slug: billdog-io-placements-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: App Store, Google Play, web checkout, and sandbox purchase processing
  name: BillDog Purchases API
  slug: billdog-io-purchases-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Record External Purchase API from BillDog, for record external purchase.
  name: BillDog Record External Purchase API
  slug: billdog-io-record-external-purchase-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: SCIM 2.0 provisioning, called by an identity provider with a minted `bd_scim_live_…` / `bd_scim_test_…` token bound to one SSO connection.
  name: BillDog SCIM API
  slug: billdog-io-scim-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Scim V2 API from BillDog, for scim v2.
  name: BillDog Scim V2 API
  slug: billdog-io-scim-v2-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: Targeted in-app survey fetching and response submission
  name: BillDog Surveys API
  slug: billdog-io-surveys-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Validate Api Key API from BillDog, for validate api key.
  name: BillDog Validate Api Key API
  slug: billdog-io-validate-api-key-api
- baseURL: https://api.billdog.io
  baseurl_source: declared
  description: The Virtual Currency API from BillDog, for virtual currency.
  name: BillDog Virtual Currency API
  slug: billdog-io-virtual-currency-api
- baseURL: https://api.billdog.io/v1
  baseurl_source: declared
  description: The Webhooks API from BillDog, for webhooks.
  name: BillDog Webhooks API
  slug: billdog-io-webhooks-api
artifact_total: 99
asyncapis:
- description: ''
  name: Billdog Io Webhooks
  slug: billdog-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/billdog-io/agentic-access/billdog-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/billdog-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/billdog-io/finops/billdog-io-finops.yml
  title: ''
  type: FinOps
  url: finops/billdog-io-finops.yml
- group: agent
  href: https://artifacts.apis.io/billdog-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/billdog-io/changelog/billdog-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/billdog-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/billdog-io/conventions/billdog-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/billdog-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/billdog-io/conventions/billdog-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/billdog-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/billdog-io/errors/billdog-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/billdog-io-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/billdog-io/well-known/billdog-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/billdog-io-security.txt
- group: build
  href: https://artifacts.apis.io/billdog-io/integrations/billdog-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/billdog-io-integration-edges.yml
- group: company
  title: ''
  type: About
  url: https://billdog.io/about
- group: start
  title: ''
  type: GettingStarted
  url: https://billdog.io/docs/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://billdog.io/auth.md
- group: operate
  title: ''
  type: Support
  url: https://billdog.io/support
- group: auth
  title: ''
  type: SecurityTxt
  url: https://billdog.io/.well-known/security.txt
- group: other
  title: ''
  type: APICatalog
  url: https://billdog.io/.well-known/api-catalog
- group: other
  title: ''
  type: AgentCard
  url: https://billdog.io/.well-known/agent-card.json
- group: agent
  title: ''
  type: MCPServer
  url: https://api.billdog.io/mcp
- group: agent
  title: ''
  type: MCPServerCard
  url: https://billdog.io/.well-known/mcp/server-card.json
- group: auth
  title: ''
  type: OAuthProtectedResource
  url: https://billdog.io/.well-known/oauth-protected-resource
- group: auth
  title: ''
  type: OAuthAuthorizationServer
  url: https://billdog.io/.well-known/oauth-authorization-server
- group: other
  title: ''
  type: OpenIDConnect
  url: https://billdog.io/.well-known/openid-configuration
- group: agent
  title: ''
  type: LLMsTxt
  url: https://billdog.io/llms.txt
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/billdogai/billdog-api/main/.spectral.yaml
- group: other
  title: ''
  type: Overlay
  url: https://raw.githubusercontent.com/billdogai/billdog-api/main/overlays/agentic-access.overlay.yaml
- group: design
  title: ''
  type: Lifecycle
  url: https://raw.githubusercontent.com/billdogai/billdog-api/main/GOVERNANCE.md
- group: operate
  title: ''
  type: Deprecation
  url: https://raw.githubusercontent.com/billdogai/billdog-api/main/GOVERNANCE.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/billdogai
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/billdogai/billdog-api
- group: operate
  title: ''
  type: Contact
  url: mailto:support@billdog.io
- group: other
  href: https://artifacts.apis.io/billdog-io/capabilities/billdog-io-capability-edges.yml
  title: BillDog Business Capability Map
  type: X-CapabilityMap
  url: capabilities/billdog-io-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/billdog-io/rate-limits/billdog-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/billdog-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/billdog-io/plans/billdog-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/billdog-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/billdog-io/json-ld/billdog-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/billdog-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/billdog-io/vocabulary/billdog-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/billdog-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/billdog-io/asyncapi/billdog-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/billdog-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/billdog-io/data-model/billdog-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/billdog-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/billdog-io/cli/billdog-io-cli.yml
  title: ''
  type: CLI
  url: cli/billdog-io-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://billdog.io/security
- group: auth
  href: https://artifacts.apis.io/billdog-io/authentication/billdog-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/billdog-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/billdog-io/conformance/billdog-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billdog-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/billdog-io/llms/billdog-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billdog-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/billdog-io/well-known/billdog-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/billdog-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/billdog-io/hosts/billdog-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/billdog-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/billdog-io/vendors/billdog-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/billdog-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/billdog-io/packages/billdog-io-packages.yml
  title: ''
  type: SDKs
  url: packages/billdog-io-packages.yml
- group: build
  href: https://artifacts.apis.io/billdog-io/packages/billdog-io-packages.yml
  title: ''
  type: Packages
  url: packages/billdog-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://billdog.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://billdog.io/status
- group: auth
  title: ''
  type: Security
  url: https://billdog.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://billdog.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://billdog.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://billdog.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://billdog.io/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/billdog-io/security/billdog-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/billdog-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/billdog-io/security/billdog-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/billdog-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/billdog-io/security/billdog-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billdog-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billdog.io/
- group: docs
  title: ''
  type: Documentation
  url: https://billdog.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://billdog.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://billdog.io/demo
- group: operate
  title: ''
  type: Support
  url: https://billdog.io/contact
- group: other
  href: https://artifacts.apis.io/billdog-io/compliance/billdog-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/billdog-io-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/billdog-io/terms/billdog-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/billdog-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/billdog-io/privacy/billdog-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billdog-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/billdog-io/eligibility/billdog-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/billdog-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/billdog-io/ai-preferences/billdog-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/billdog-io-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://billdog.io/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-21'
  detail: BillDog provides a platform with SDKs and services but no distinct software product exposing a public API beyond its documented spec.
  evidence:
  - status: 200
    url: https://billdog.io/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-02'
description: BillDog is the unified growth and monetization platform for mobile apps and SaaS products. One SDK and one unified customer record replace separate vendors for native and web paywalls, subscriptions, ClickHouse product and revenue analytics, CortX AI intelligence, visual engagement journeys (push, email, SMS, in‑app), micro‑surveys, BillDog Auth (passkeys, OAuth, SSO, SCIM), feature flags, A/B experiments, and virtual currencies. The platform is backed by a 137‑operation OpenAPI 3.0.3 REST API and a governed 64‑tool OAuth 2.1 MCP server.
finops:
- has_sources: true
  method: derived
  name: BillDog Finops
  primary_unit: ''
  service_category: ''
  slug: billdog-io-finops
  template: true
image: https://billdog.io/og-default.png
json_schemas:
- name: ApiKeyValidationResponse
  property_count: 4
  slug: billdog-io-api-key-validation-response
- name: AttemptResult
  property_count: 8
  slug: billdog-io-attempt-result
- name: AuthEnvelope
  property_count: 3
  slug: billdog-io-auth-envelope
- name: AuthStrategy
  property_count: 0
  slug: billdog-io-auth-strategy
- name: CodePurpose
  property_count: 0
  slug: billdog-io-code-purpose
- name: CustomerInfoResponse
  property_count: 21
  slug: billdog-io-customer-info-response
- name: HeadlessPlacementData
  property_count: 12
  slug: billdog-io-headless-placement-data
- name: HealthCheckResponse
  property_count: 2
  slug: billdog-io-health-check-response
- name: HostedPlacementData
  property_count: 11
  slug: billdog-io-hosted-placement-data
- name: HostedWallResources
  property_count: 6
  slug: billdog-io-hosted-wall-resources
- name: IdentifierKind
  property_count: 0
  slug: billdog-io-identifier-kind
- name: Offering
  property_count: 14
  slug: billdog-io-offering
- name: OfferingVersionCheckResponse
  property_count: 9
  slug: billdog-io-offering-version-check-response
- name: OfferingWire
  property_count: 9
  slug: billdog-io-offering-wire
- name: OfferingsListResponse
  property_count: 4
  slug: billdog-io-offerings-list-response
- name: OfferingsPagination
  property_count: 4
  slug: billdog-io-offerings-pagination
- name: PaywallConfiguration
  property_count: 8
  slug: billdog-io-paywall-configuration
- name: PaywallVersionCheckResponse
  property_count: 6
  slug: billdog-io-paywall-version-check-response
- name: PlacementExperiment
  property_count: 3
  slug: billdog-io-placement-experiment
- name: Placement
  property_count: 15
  slug: billdog-io-placement
- name: PostFunctionsV1CreateWebCheckoutRequest
  property_count: 10
  slug: billdog-io-post-functions-v1-create-web-checkout-request
- name: PostFunctionsV1CreateWebCheckoutResponse
  property_count: 11
  slug: billdog-io-post-functions-v1-create-web-checkout-response
- name: PostFunctionsV1RedeemPurchaseRequest
  property_count: 1
  slug: billdog-io-post-functions-v1-redeem-purchase-request
- name: PostFunctionsV1RedeemPurchaseResponse
  property_count: 18
  slug: billdog-io-post-functions-v1-redeem-purchase-response
- name: PostV1IngestEventsRequest
  property_count: 4
  slug: billdog-io-post-v1-ingest-events-request
- name: PostV1VirtualCurrencyTransactionsRequest
  property_count: 5
  slug: billdog-io-post-v1-virtual-currency-transactions-request
- name: PurchaseRequest
  property_count: 26
  slug: billdog-io-purchase-request
- name: SessionClaims
  property_count: 17
  slug: billdog-io-session-claims
- name: SubscriptionCommitment
  property_count: 4
  slug: billdog-io-subscription-commitment
- name: TimestampInput
  property_count: 0
  slug: billdog-io-timestamp-input
jsonld:
- class_count: 6
  name: Billdog Io Context
  property_count: 40
  slug: billdog-io-context
layout: provider
mcp_servers:
- description: ''
  name: BillDog MCP Server
  slug: mcp
modified: '2026-11-02'
name: BillDog
nav: Providers
network: true
overview: 'BillDog publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Admin API, Analytics API, Auth Account API, and 50 more. Tagged areas include Artificial Intelligence, Analytics, Monetization, Software-as-a-Service, and Platform.


  The BillDog catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BillDog''s developer surface includes changelog, getting-started guide, authentication, support, CLI, engineering blog, API reference, and 60 more developer resources.'
plans:
- name: BillDog Plans Pricing
  plan_count: 7
  slug: billdog-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 18
  name: BillDog Rate Limits
  slug: billdog-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: BillDog API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: billdog-io-rules
score:
  band: exemplar
  composite: 73.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 65.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.84
  coverage:
    artifact_dirs: 41
    catalog_earned: 90.8
    catalog_earned_first_party: 24.0
    catalog_gap: 24.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.3
  facets:
    access_clarity: 80.9
    contract_governance: 34.1
    contract_quality: 49.0
    developer_ergonomics: 64.5
    discoverability: 91.7
    operational_transparency: 85.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 35
      marker_coverage: 98.1
      total: 54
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
  trend: rising
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: BillDog Authentication
  slug: billdog-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BillDog Domain Security
  slug: billdog-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BillDog Vulnerability Disclosure
  slug: billdog-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: BillDog Trust Center
  slug: billdog-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 4
skills:
- name: billdog-io-create-and-list-offerings
  slug: billdog-io-create-and-list-offerings
  url: https://artifacts.apis.io/billdog-io/skills/billdog-io-create-and-list-offerings.md
- name: billdog-io-manage-customer-entitlements
  slug: billdog-io-manage-customer-entitlements
  url: https://artifacts.apis.io/billdog-io/skills/billdog-io-manage-customer-entitlements.md
- name: billdog-io-paywalls-list-and-fetch
  slug: billdog-io-paywalls-list-and-fetch
  url: https://artifacts.apis.io/billdog-io/skills/billdog-io-paywalls-list-and-fetch.md
- name: billdog-io-purchase-web-checkout-flow
  slug: billdog-io-purchase-web-checkout-flow
  url: https://artifacts.apis.io/billdog-io/skills/billdog-io-purchase-web-checkout-flow.md
slug: billdog-io
tags:
- Artificial Intelligence
- Analytics
- Monetization
- Software-as-a-Service
- Platform
- Company
website: https://billdog.io/
---
