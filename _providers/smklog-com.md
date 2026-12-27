---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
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
    agentic_commerce: self
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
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
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 86.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 4
  name: SMKlog Agentic Access
  operation_count: 16
  slug: smklog-com-agentic-access
  summary_line: 16 operations · 6 acting · 4 human-in-the-loop
api_count: 4
apis:
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  conformant_ops: 1
  description: Liveness.
  name: SMKlog Operations API
  phrasing_intents:
  - id: status
    intent: Check the service is up
    question: Is the SMKlog service up right now?
  phrasing_ops: 1
  slug: smklog-com-operations-api
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Carrier rating rules: the billable (dimensional) weight of a box under the USPS, UPS and FedEx rules (the 139 divisor), and whether it fits parcel and USPS size limits.'
  name: SMKlog Dimensional Weight API
  phrasing_intents:
  - id: calculateBillableWeight
    intent: Calculate a box's billable weight
    question: What is the dimensional weight a carrier would bill for my box?
  phrasing_ops: 1
  slug: smklog-com-dimensional-weight-api
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Carrier service calendar: the carriers’ own send-by dates for delivery by the winter holidays (USPS and FedEx; UPS publishes none), marked for today.'
  name: SMKlog Holiday Shipping API
  phrasing_intents:
  - id: getHolidayShippingDeadlines
    intent: Read carrier holiday shipping deadlines
    question: When should I ship a package to arrive by Christmas?
  phrasing_ops: 1
  slug: smklog-com-holiday-shipping-api
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  conformant_ops: 3
  description: 'Agentic checkout for shipping labels: an agent prepares a hosted payment session and hands the human a payment link; the human pays on smklog.com through Stripe Checkout. Create, create-or-update by y'
  name: SMKlog Payments API
  phrasing_intents:
  - id: createPaymentSession
    intent: Create a checkout session for a parcel label
    question: How do I price a shipment and hand the customer a checkout link to pay for it?
  - id: upsertPaymentSession
    intent: Create or update a payment session by external id
    question: Can I update a payment session using my own external id in the path?
  - id: getCheckoutStatus
    intent: Check the status of a payment session
    question: Has the customer paid for their shipment yet?
  - id: cancelPaymentSession
    intent: Cancel a payment session before checkout
    question: Can I cancel a payment session before the customer opens checkout?
  - id: updatePaymentSession
    intent: Re-price or change a payment session by session id
    question: Can I change the service on a payment session after it was created?
  phrasing_ops: 5
  slug: smklog-com-payments-api
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Parcel price benchmark data: the monthly SMKlog parcel shipping price index, what six common boxes cost to ship from Newark, NJ to five US cities with every service quoted, published as open data (CC '
  name: SMKlog Price Index API
  phrasing_intents:
  - id: getPriceIndex
    intent: Read the monthly parcel shipping price index
    question: What is the cheapest checkout price for a 20 lb box shipped from Newark to Chicago right now?
  phrasing_ops: 1
  slug: smklog-com-price-index-api
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Refund status for label payments, the after-sale question a customer asks: whether the payment behind a session was refunded, why and how much. Unused USPS labels are refunded automatically, and a pai'
  name: SMKlog Refunds API
  phrasing_intents:
  - id: getRefundStatus
    intent: Check whether a payment was refunded
    question: Was the payment behind a checkout session refunded?
  phrasing_ops: 1
  slug: smklog-com-refunds-api
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  description: 'Parcel rating and rate shopping: live rates from USPS, UPS, FedEx and DHL Express for one parcel sent from a US origin, with transit times, each rate a checkout total for a shipping label.'
  name: SMKlog Shipping Rates API
  phrasing_intents:
  - id: getParcelQuote
    intent: Price a US parcel shipment across carriers
    question: How much will it cost to ship a guitar from a US ZIP to London?
  phrasing_ops: 1
  slug: smklog-com-shipping-rates-api
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Dangerous goods and prohibited items acceptance rules: what SMKlog will not ship, what ships only with conditions (ground only, lithium battery marks), and the lithium battery rules the checkout appli'
  name: SMKlog Shipping Restrictions API
  phrasing_intents:
  - id: getShippingRestrictions
    intent: Read shipping restrictions and lithium battery rules
    question: What items can't be shipped through SMKlog?
  phrasing_ops: 1
  slug: smklog-com-shipping-restrictions-api
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  description: 'Shipment tracking and visibility for labels bought on smklog.com: the latest status, the carrier scan events and the estimated delivery date.'
  name: SMKlog Tracking API
  phrasing_intents:
  - id: trackParcel
    intent: Track a label bought on smklog.com
    question: Where is the package whose label I bought on smklog.com?
  phrasing_ops: 1
  slug: smklog-com-tracking-api
- baseURL: https://quote-api.smklog.com
  baseurl_source: declared
  description: Requests SMKlog makes to your endpoint.
  name: SMKlog Webhooks API
  phrasing_intents:
  - id: receivePaymentSessionEvent
    intent: Receive a payment session stage event
    question: How do I know when a payment session reaches paid or delivered?
  phrasing_ops: 1
  slug: smklog-com-webhooks-api
artifact_total: 47
asyncapis:
- description: 'What SMKlog sends to an agent''s endpoint after a payment session is created with a callback_url (createPaymentSession, upsertPaymentSession or updatePaymentSession on https://quote-api.smklog.com): on'
  name: SMKlog payment-session webhooks
  slug: smklog-com-webhooks
collections:
- collection_type: postman
  name: SMKlog Quote API 1.6.0
  slug: postman-smklog-com-quote-api
common:
- group: auth
  title: Operation Certification (live-call conformance, 9 operations, 2026-12-23)
  type: Certification
  url: https://artifacts.apis.io/smklog-com/certification/status.yml
- group: design
  href: https://artifacts.apis.io/smklog-com/json-ld/smklog-com-agent-onboarding-howto.jsonld
  title: 'HowTo: get live parcel rates and prepare a label checkout with SMKlog as an AI agent (no human step)'
  type: JSONLD
  url: json-ld/smklog-com-agent-onboarding-howto.jsonld
- group: design
  href: https://artifacts.apis.io/smklog-com/json-ld/smklog-com-agent-onboarding-faq.jsonld
  title: 'FAQ: agent onboarding with SMKlog'
  type: JSONLD
  url: json-ld/smklog-com-agent-onboarding-faq.jsonld
- group: design
  href: https://artifacts.apis.io/smklog-com/rules/smklog-com-rules.yml
  title: ''
  type: Spectral
  url: rules/smklog-com-rules.yml
- group: design
  href: https://artifacts.apis.io/smklog-com/vocabulary/smklog-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smklog-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smklog-com/agentic-access/smklog-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smklog-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/smklog-com/rules/smklog-com-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/smklog-com-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/smklog-com/asyncapi/smklog-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/smklog-com-webhooks.yml
- group: other
  href: https://artifacts.apis.io/smklog-com/hosts/smklog-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smklog-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/smklog-com/integrations/smklog-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/smklog-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smklog-com/vendors/smklog-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smklog-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/smklog-com/packages/smklog-com-packages.yml
  title: ''
  type: SDKs
  url: packages/smklog-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/smklog-com/security/smklog-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smklog-com-trust-center.yml
- group: auth
  title: ''
  type: Authentication
  url: https://smklog.com/auth.md
- group: commercial
  title: ''
  type: Pricing
  url: https://smklog.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smklog.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smklog.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://smklog.com/auth.md#registration
- group: start
  title: ''
  type: APIOnboarding
  url: https://smklog.com/.well-known/api-onboarding
- group: design
  title: ''
  type: AuthorizationServerMetadata
  url: https://quote-api.smklog.com/.well-known/oauth-authorization-server
- group: design
  title: ''
  type: ProtectedResourceMetadata
  url: https://quote-api.smklog.com/.well-known/oauth-protected-resource
- group: agent
  title: ''
  type: AgenticAccess
  url: https://smklog.com/developers/agentic-access.yaml
- group: design
  title: ''
  type: Webhooks
  url: https://smklog.com/developers/webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://smklog.com/developers/webhooks-inbound.openapi.json
- group: design
  title: ''
  type: Idempotency
  url: https://smklog.com/developers/#idempotency
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://smklog.com/trust/global-privacy-control
- group: learn
  title: ''
  type: TrainingDataSummary
  url: https://smklog.com/trust/training-data
- group: other
  title: ''
  type: AITransparency
  url: https://smklog.com/trust/training-data
- group: other
  title: ''
  type: NoticeAndAction
  url: https://smklog.com/trust/notice-and-action
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://smklog.com/trust/accessibility
- group: other
  title: ''
  type: AgeAssurance
  url: https://smklog.com/terms#age
- group: auth
  title: ''
  type: SecurityTxt
  url: https://smklog.com/.well-known/security.txt
- group: other
  title: ''
  type: x-ai-catalog
  url: https://smklog.com/.well-known/ai-catalog.json
- group: agent
  title: ''
  type: MCPServer
  url: https://quote-api.smklog.com/mcp
- group: other
  title: ''
  type: AgentCard
  url: https://smklog.com/.well-known/agent-card.json
- group: agent
  title: ''
  type: x-agentic-commerce
  url: https://smklog.com/.well-known/ucp.json
- group: other
  title: ''
  type: x-http-message-signatures
  url: https://smklog.com/.well-known/http-message-signatures-directory
- group: other
  href: https://artifacts.apis.io/smklog-com/capabilities/smklog-com-capability-edges.yml
  title: SMKlog Business Capability Map
  type: CapabilityMap
  url: capabilities/smklog-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/smklog-com/plans/smklog-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smklog-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smklog-com/rate-limits/smklog-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smklog-com-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://smklog.com/feed.xml
- group: other
  href: https://artifacts.apis.io/smklog-com/overlays/smklog-com-quote-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smklog-com-quote-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/smklog-com/security/smklog-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smklog-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://smklog.com/
- group: docs
  title: ''
  type: Documentation
  url: https://smklog.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://quote-api.smklog.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://smklog.com/repack-line
- group: operate
  title: ''
  type: Support
  url: https://smklog.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://smklog.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smklog.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smklog.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smklog
- group: agent
  href: https://artifacts.apis.io/smklog-com/llms/smklog-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smklog-com-llms.txt
- group: agent
  title: Provider-hosted llms.txt
  type: LLMsTxt
  url: https://smklog.com/llms.txt
- group: other
  href: https://artifacts.apis.io/smklog-com/a2a/smklog-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/smklog-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/smklog-com/mcp/smklog-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smklog-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smklog-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/smklog-com/well-known/smklog-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smklog-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/smklog-com/well-known/smklog-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smklog-com-security.txt
- group: auth
  title: ''
  type: Security
  url: https://smklog.com/.well-known/security.txt
- group: build
  href: https://artifacts.apis.io/smklog-com/packages/smklog-com-packages.yml
  title: ''
  type: Packages
  url: packages/smklog-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/smklog-com/authentication/smklog-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smklog-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smklog-com/scopes/smklog-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/smklog-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/smklog-com/security/smklog-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smklog-com-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://smklog.com/privacy
- group: company
  title: ''
  type: About
  url: https://smklog.com/about
- group: other
  title: Founder and CEO
  type: Leadership
  url: https://smklog.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://smklog.com/news/
- group: company
  title: Cost guides (1,600+ articles, Atom feed at /feed.xml)
  type: Blog
  url: https://smklog.com/lp/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://smklog.com/developers/
- group: build
  title: ''
  type: Examples
  url: https://smklog.com/developers/samples/
- group: other
  title: ''
  type: Playground
  url: https://smklog.com/developers/playground
- group: start
  title: ''
  type: Console
  url: https://smklog.com/developers/playground
- group: build
  title: ''
  type: Postman
  url: https://smklog.com/developers/postman/smklog-quote-api.postman_collection.json
- group: auth
  title: ''
  type: OAuthAuthorizationServer
  url: https://quote-api.smklog.com/.well-known/oauth-authorization-server
- group: auth
  title: ''
  type: OAuthProtectedResource
  url: https://quote-api.smklog.com/.well-known/oauth-protected-resource
- group: commercial
  title: ''
  type: Plans
  url: https://smklog.com/pricing
- group: commercial
  title: ''
  type: FinOps
  url: https://smklog.com/developers/finops.yaml
- group: operate
  title: ''
  type: RateLimits
  url: https://smklog.com/developers/rate-limits
- group: operate
  title: Rate limits, machine-readable
  type: RateLimits
  url: https://smklog.com/developers/rate-limits.yaml
- group: operate
  title: ''
  type: StatusPage
  url: https://smklog.com/developers/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://smklog.com/news/
- group: design
  title: ''
  type: Versioning
  url: https://smklog.com/developers/#versioning
- group: design
  title: ''
  type: SpectralRules
  url: https://smklog.com/developers/spectral.yaml
- group: design
  title: ''
  type: Vocabulary
  url: https://smklog.com/developers/vocabulary.yaml
- group: other
  title: ''
  type: Overlay
  url: https://smklog.com/developers/overlay.yaml
- group: design
  title: ''
  type: JSONLD
  url: https://smklog.com/developers/schemas/context.jsonld
- group: other
  title: ''
  type: SBOM
  url: https://smklog.com/developers/sbom.cdx.json
- group: auth
  title: ''
  type: TrustCenter
  url: https://smklog.com/trust/
- group: auth
  title: ''
  type: Compliance
  url: https://smklog.com/trust/compliance
- group: operate
  title: ''
  type: Deprecation
  url: https://smklog.com/trust/commitments#deprecation
- group: operate
  title: ''
  type: SupportLifetime
  url: https://smklog.com/trust/commitments#support-lifetime
- group: operate
  title: ''
  type: IncidentNotification
  url: https://smklog.com/trust/commitments#incident-notification
- group: other
  title: ''
  type: ExitAssistance
  url: https://smklog.com/trust/commitments#exit-assistance
- group: other
  title: ''
  type: TransparencyReport
  url: https://smklog.com/trust/commitments#transparency-report
- group: operate
  title: ''
  type: RoadMap
  url: https://smklog.com/trust/commitments#roadmap
- group: other
  title: ''
  type: Subprocessors
  url: https://smklog.com/trust/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://smklog.com/trust/data-residency
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://smklog.com/.well-known/security.txt
- group: operate
  title: ''
  type: Contact
  url: mailto:info@smklog.com
- group: other
  title: ''
  type: APICatalog
  url: https://smklog.com/.well-known/api-catalog
- group: other
  title: ''
  type: AICatalog
  url: https://smklog.com/.well-known/ai-catalog.json
- group: agent
  title: ''
  type: MCPServerCard
  url: https://smklog.com/.well-known/mcp/server-card.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://smklog.com/.well-known/agent-skills/index.json
- group: other
  title: ''
  type: HTTPMessageSignatures
  url: https://smklog.com/.well-known/http-message-signatures-directory
- group: build
  title: MCP stdio bridge (open source)
  type: GitHubRepository
  url: https://github.com/smklog/parcel-shipping-rates-mcp
- group: design
  href: https://artifacts.apis.io/smklog-com/rules/smklog-com-spectral-rules.yml
  title: Provider-published copy (first-party)
  type: SpectralRules
  url: rules/smklog-com-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/smklog-com/vocabulary/smklog-com-vocabulary.yaml
  title: Provider-published copy (first-party)
  type: Vocabulary
  url: vocabulary/smklog-com-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/smklog-com/finops/smklog-com-finops.yml
  title: Provider-published copy (first-party)
  type: FinOps
  url: finops/smklog-com-finops.yml
- group: design
  href: https://artifacts.apis.io/smklog-com/json-ld/smklog-com-context.jsonld
  title: Provider-published copy (first-party)
  type: JSONLD
  url: json-ld/smklog-com-context.jsonld
- group: build
  href: https://artifacts.apis.io/smklog-com/postman/smklog-com-quote-api.postman_collection.json
  title: Provider-published copy (first-party)
  type: Postman
  url: postman/smklog-com-quote-api.postman_collection.json
- group: other
  href: https://artifacts.apis.io/smklog-com/overlays/smklog-com-agent-crosswalk-overlay.yaml
  title: Provider-published copy (first-party)
  type: Overlay
  url: overlays/smklog-com-agent-crosswalk-overlay.yaml
- group: build
  href: https://artifacts.apis.io/smklog-com/examples/smklog-com-get-parcel-quote-request-example.json
  title: Provider-published example payloads (6 files in examples/)
  type: Examples
  url: examples/smklog-com-get-parcel-quote-request-example.json
- group: build
  title: Official client libraries (open source)
  type: GitHubRepository
  url: https://github.com/smklog/smklog-sdk
- group: build
  title: 'JavaScript / TypeScript SDK (npm: smklog)'
  type: SDK
  url: https://www.npmjs.com/package/smklog
- group: build
  title: 'Python SDK (PyPI: smklog-sdk)'
  type: SDK
  url: https://pypi.org/project/smklog-sdk/
- group: build
  title: Go SDK (module github.com/smklog/smklog-sdk/go)
  type: SDK
  url: https://github.com/smklog/smklog-sdk/tree/main/go
- group: build
  title: smklog command line (ships with the Python package)
  type: CLI
  url: https://pypi.org/project/smklog-sdk/#command-line
- group: commercial
  href: https://artifacts.apis.io/smklog-com/terms/smklog-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smklog-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smklog-com/privacy/smklog-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smklog-com-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/smklog-com/deprecation/smklog-com-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/smklog-com-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/smklog-com/eligibility/smklog-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smklog-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://quote-api.smklog.com/.well-known/agent-skills/index.json
created: '2026-09-19'
description: 'SMKlog (SMKLOG-2022 LLC, Berkeley Heights, New Jersey) is an independent US parcel shipping calculator and label seller: describe an item in plain words, get live USPS, UPS, FedEx and DHL Express rates from a US origin to the US, Canada, the UK, Germany or Australia, and buy the label online. The same pricing engine is published for machines as the SMKlog Quote API on quote-api.smklog.com: an OpenAPI 3.1 contract with no key required, a remote MCP server with five tools (plus an open-source stdio bridge), an A2A agent card, an RFC 9727 api-catalog, RFC 8414/9728 OAuth metadata for an optional client_credentials rate-limit tier, two provider-published Agent Skills and an llms.txt. Agents price and prepare checkout; a human always completes payment on smklog.com.'
examples:
- key_count: 4
  name: SMKlog Cancel Payment Session Responses Example
  slug: smklog-com-cancel-payment-session-responses-example
- key_count: 4
  name: SMKlog Create Payment Session Request Example
  slug: smklog-com-create-payment-session-request-example
- key_count: 4
  name: SMKlog Create Payment Session Responses Example
  slug: smklog-com-create-payment-session-responses-example
- key_count: 4
  name: SMKlog Get Checkout Status Responses Example
  slug: smklog-com-get-checkout-status-responses-example
- key_count: 4
  name: SMKlog Get Parcel Quote Request Example
  slug: smklog-com-get-parcel-quote-request-example
- key_count: 4
  name: SMKlog Get Parcel Quote Responses Example
  slug: smklog-com-get-parcel-quote-responses-example
- key_count: 4
  name: SMKlog Status Responses Example
  slug: smklog-com-status-responses-example
finops:
- has_sources: true
  method: authored
  name: SMKlog Finops
  primary_unit: ''
  service_category: Parcel shipping labels
  slug: smklog-com-finops
  template: false
image: https://smklog.com/assets/icon-512.png
json_schemas:
- name: CheckoutSessionRequest
  property_count: 7
  slug: smklog-com-checkout-session-request
- name: CheckoutSession
  property_count: 10
  slug: smklog-com-checkout-session
- name: CheckoutStatus
  property_count: 10
  slug: smklog-com-checkout-status
- name: Liveness
  property_count: 5
  slug: smklog-com-liveness
- name: Package
  property_count: 8
  slug: smklog-com-package
- name: Problem
  property_count: 3
  slug: smklog-com-problem
- name: QuoteRequest
  property_count: 11
  slug: smklog-com-quote-request
- name: QuoteResponse
  property_count: 10
  slug: smklog-com-quote-response
- name: Rate
  property_count: 9
  slug: smklog-com-rate
- name: WebhookEvent
  property_count: 5
  slug: smklog-com-webhook-event
jsonld:
- class_count: 0
  name: Smklog Com Agent Onboarding Faq Context
  property_count: 0
  slug: smklog-com-agent-onboarding-faq
- class_count: 0
  name: Smklog Com Agent Onboarding Howto Context
  property_count: 0
  slug: smklog-com-agent-onboarding-howto
- class_count: 9
  name: Smklog Com Context
  property_count: 65
  slug: smklog-com-context
layout: provider
mcp_servers:
- description: ''
  name: SMKlog MCP Server
  slug: mcp
modified: '2026-12-07'
name: SMKlog
nav: Providers
network: true
overview: 'SMKlog publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Operations API, Dimensional Weight API, Holiday Shipping API, and 7 more. Tagged areas include Company, Shipping, Logistics, Parcel Shipping, and Shipping Rates.


  The SMKlog catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 2 Spectral governance rulesets.


  SMKlog''s developer surface includes authentication, pricing, signup flow, documentation, API reference, getting-started guide, support, and 116 more developer resources.'
plans:
- name: SMKlog Plans Pricing
  plan_count: 5
  slug: smklog-com-plans-pricing
- name: SMKlog Price Estimates
  plan_count: 0
  slug: smklog-com-price-estimates
random_paper: 17
rate_limits:
- limit_count: 3
  name: SMKlog Rate Limits
  slug: smklog-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: SMKlog API Rules
  rule_count: 76
  severity_counts:
    error: 66
    hint: 0
    info: 5
    warn: 5
  slug: smklog-com-rules
- authorship: unmarked
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: SMKlog API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 5
    warn: 7
  slug: smklog-com-spectral-rules
scopes:
- name: SMKlog Scopes
  scope_count: 1
  slug: smklog-com-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: exemplar
  composite: 100.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 11.3
      facet: regulatory
      mean: 15.1
      score: 90.4
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 88.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 109.45
  coverage:
    artifact_dirs: 48
    catalog_earned: 97.5
    catalog_earned_first_party: 29.0
    catalog_gap: 17.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 59.1
    contract_quality: 89.5
    developer_ergonomics: 100.0
    discoverability: 100.0
    operational_transparency: 95.2
  previous_composite: 100.0
  provenance:
    agentic_access: first-party
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 90.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/smklog-com/smklog-com-2026-10-11T130009.png
security:
- kind: authentication
  name: SMKlog Authentication
  slug: smklog-com-authentication
  summary_line: none/oauth2 · 2 schemes
- kind: domain-security
  name: SMKlog Domain Security
  slug: smklog-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SMKlog Vulnerability Disclosure
  slug: smklog-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SMKlog Trust Center
  slug: smklog-com-trust-center
  summary_line: PCI DSS
skill_count: 2
skills:
- name: create-checkout-link
  slug: smklog-com-create-checkout-link
  url: https://artifacts.apis.io/smklog-com/skills/smklog-com-create-checkout-link.md
- name: get-parcel-quote
  slug: smklog-com-get-parcel-quote
  url: https://artifacts.apis.io/smklog-com/skills/smklog-com-get-parcel-quote.md
slug: smklog-com
tags:
- Company
- Shipping
- Logistics
- Parcel Shipping
- Shipping Rates
- Shipping Labels
- E-Commerce
- Agents
- MCP
- A2A
website: https://smklog.com/
---
