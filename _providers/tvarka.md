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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Tvarka ATK API Agentic Access
  operation_count: 43
  slug: tvarka-agentic-access
  summary_line: 43 operations · 29 acting
api_count: 4
apis:
- description: The Tvarka ATK API API from Tvarka ATK API — 0 operation(s) for tvarka atk api.
  name: Tvarka ATK API Tvarka ATK API
  slug: tvarka-atk-api-tvarka-atk-api-api
- description: The Tvarka ATK QES Signing API (paid Tier Addendum) API from Tvarka ATK API — 0 operation(s) for tvarka atk qes signing api (paid tier addendum).
  name: Tvarka ATK API Tvarka ATK QES Signing API (paid Tier Addendum) API
  slug: tvarka-atk-api-tvarka-atk-qes-signing-api-paid-tier-addendum-api
- baseURL: https://atk.tvarka.pro/v1
  baseurl_source: contract
  description: 'Machine channel for Tvarka Sign: post a document and a list of signers and Tvarka runs its ordinary qualified signing ceremony for each of them on the hosted page or in the Tvarka Sign mobile app (LT '
  name: Tvarka Sign API
  phrasing_intents:
  - id: createSignRequest
    intent: Start a card signing request
    question: How do I start a signing ceremony with a card reader?
  - id: submitSignCertificate
    intent: Submit the card's signing certificate
    question: How do I submit the card's certificate so the signing can proceed?
  - id: completeSign
    intent: Submit the card signature and finish signing
    question: How do I submit the raw signature from the card reader?
  - id: getSignRequest
    intent: Poll a signing request's status
    question: Has the card finished signing my request yet?
  - id: downloadSignedDocument
    intent: Download the signed container
    question: Where do I download the signed document from?
  - id: cancelSignRequest
    intent: Cancel a signing request
    question: Can I cancel a signing request that hasn't finished?
  - id: getSignPairing
    intent: Get the NFC pairing token
    question: How do I pair a phone to a card reader for NFC signing?
  phrasing_ops: 7
  slug: tvarka-sign-api
- baseURL: https://atk.tvarka.pro/v1
  baseurl_source: declared
  description: The eID authentication ceremony (`/v1/auth/*`).
  name: Tvarka ATK API Auth API
  phrasing_intents:
  - id: createAuthRequest
    intent: Request a card authentication
    question: How do I ask a user to authenticate with their card at a reader?
  - id: submitAuthCertificate
    intent: Submit the card's authentication certificate
    question: How does the client send the card's certificate back to the server?
  - id: completeAuth
    intent: Submit the card signature and get the verified identity
    question: How do I prove the card signed the challenge?
  - id: getAuthRequest
    intent: Poll or fetch an authentication request
    question: Has the user finished their card authentication yet?
  - id: cancelAuthRequest
    intent: Cancel an authentication request
    question: Can I cancel an authentication request before the user finishes?
  phrasing_ops: 5
  slug: tvarka-auth-api
- baseURL: https://sign-api.tvarka.pro
  baseurl_source: contract
  description: The Batches API from Tvarka ATK API — 2 operation(s) for batches.
  name: Tvarka ATK API Batches API
  phrasing_intents:
  - id: createBatch
    intent: Raise a batch of signing ceremonies
    question: How do I start a batch of qualified signings for several signers?
  - id: getBatch
    intent: Poll a signing batch
    question: What is the status of each signing in a batch?
  phrasing_ops: 2
  slug: tvarka-batches-api
- baseURL: https://atk.tvarka.pro/v1
  baseurl_source: declared
  description: The Erasure API from Tvarka ATK API — 3 operation(s) for erasure.
  name: Tvarka ATK API Erasure API
  phrasing_intents:
  - id: deleteAuthRequest
    intent: Erase an authentication request
    question: Can I erase an authentication request on demand for GDPR?
  - id: bulkErasure
    intent: Erase all terminal requests
    question: How do I erase every terminal request of my provider at once?
  - id: deleteSignRequest
    intent: Erase a signing request
    question: Can I erase a signing request on demand for GDPR?
  phrasing_ops: 3
  slug: tvarka-erasure-api
- baseURL: https://sign-api.tvarka.pro
  baseurl_source: contract
  description: The Files API from Tvarka ATK API — 2 operation(s) for files.
  name: Tvarka ATK API Files API
  phrasing_intents:
  - id: uploadFile
    intent: Store a document for reuse
    question: How do I upload a document once so I can reuse it in several signings?
  - id: getFile
    intent: Inspect a stored document
    question: What does a stored file contain, and how long does it last?
  - id: deleteFile
    intent: Purge a stored document
    question: How do I delete a document I stored for reuse?
  phrasing_ops: 3
  slug: tvarka-files-api
- baseURL: https://atk.tvarka.pro/v1
  baseurl_source: declared
  description: Post-signature timestamp and long-term-validation upgrades.
  name: Tvarka ATK API LTV API
  phrasing_intents:
  - id: timestampDocument
    intent: Add qualified timestamps to signatures
    question: How do I add an RFC 3161 timestamp to an XAdES signature?
  - id: archiveDocument
    intent: Upgrade a PAdES B-T signature to B-LT
    question: How do I upgrade a PAdES B-T signature to long-term archival?
  - id: downloadServiceDocument
    intent: Download timestamp or archive output
    question: How do I download the timestamped or archived signature?
  phrasing_ops: 3
  slug: tvarka-ltv-api
- baseURL: https://atk.tvarka.pro/v1
  baseurl_source: declared
  description: NFC remote pairing - complete a request by tapping a card on a different device.
  name: Tvarka ATK API Pairing API
  phrasing_intents:
  - id: getAuthPairing
    intent: Get a pairing QR for NFC authentication
    question: How does the phone pair with an NFC reader for authentication?
  - id: claimPairing
    intent: Claim a pairing token from the phone
    question: How does the reader accept the pairing token the phone tapped?
  phrasing_ops: 2
  slug: tvarka-pairing-api
- baseURL: https://sign-api.tvarka.pro
  baseurl_source: contract
  description: Create and follow a signing.
  name: Tvarka ATK API Signings API
  phrasing_intents:
  - id: listSignings
    intent: List signing ceremonies
    question: Which signing ceremonies have I created?
  - id: createSigning
    intent: Start a signing ceremony
    question: How do I start a signing ceremony for a document?
  - id: getSigning
    intent: Get a signing and its signers
    question: What is the current state of a signing and each signer?
  - id: updateSigning
    intent: Extend a signing's expiry
    question: Can I extend the expiry of a signing?
  - id: eraseSigning
    intent: Erase a signing
    question: How do I cancel and erase a live signing?
  - id: archiveSigning
    intent: Archive a signing's output
    question: How do I archive a signing's output so it can still be validated later?
  - id: listComments
    intent: Read comments on a signing
    question: What comments have been added to a signing?
  - id: addComment
    intent: Add a comment to a signing
    question: How do I add a note to a signing for my audit trail?
  phrasing_ops: 16
  slug: tvarka-signings-api
- baseURL: https://atk.tvarka.pro/v1
  baseurl_source: declared
  description: The Tvarka ATK API API from Tvarka ATK API — 0 operation(s) for tvarka atk api.
  name: Tvarka ATK API Tvarka ATK API
  slug: tvarka-tvarka-atk-api-api
- baseURL: https://sign-api.tvarka.pro
  baseurl_source: contract
  description: The Tvarka Sign API API from Tvarka ATK API — 0 operation(s) for tvarka sign api.
  name: Tvarka ATK API Tvarka Sign API
  slug: tvarka-tvarka-sign-api-api
- baseURL: https://atk.tvarka.pro/v1
  baseurl_source: declared
  description: Standalone advisory validation of signed artifacts.
  name: Tvarka ATK API Validation API
  phrasing_intents:
  - id: validateDocument
    intent: Validate a signed document or container
    question: How do I check whether a signed document passed SiVa validation?
  phrasing_ops: 1
  slug: tvarka-validation-api
- baseURL: https://atk.tvarka.pro/v1
  baseurl_source: declared
  description: Keys for verifying the optional `assertion` JWT.
  name: Tvarka ATK API Well Known API
  phrasing_intents:
  - id: getJwks
    intent: Get the JWKS for verifying an assertion JWT
    question: Where do I get the public keys to verify an assertion JWT?
  phrasing_ops: 1
  slug: tvarka-well-known-api
arazzos:
- description: The full ATK authentication ceremony - create an audience-bound request on the backend, submit the card certificate, return the card signature, and read the verified identity.
  name: Authenticate a person with a Lithuanian eID card
  slug: tvarka-atk-api-authenticate-eid-card
- description: The ATK signing ceremony for a PAdES container - create the request, submit the card signing certificate, return the signature, check both result axes, then download the signed PDF.
  name: Sign a PDF with a qualified electronic signature
  slug: tvarka-atk-api-sign-pades-document
- description: The three stateless trust services in sequence - validate a container, add qualified timestamps to untimestamped XAdES, upgrade PAdES B-T to B-LT, then download the output.
  name: Validate, timestamp and archive an existing signed document
  slug: tvarka-atk-api-timestamp-and-archive
artifact_total: 46
asyncapis:
- description: ''
  name: Tvarka Atk Api Webhooks
  slug: tvarka-atk-api-webhooks
- description: ''
  name: Tvarka Sign Api Webhooks
  slug: tvarka-sign-api-webhooks
collections:
- collection_type: open
  name: Tvarka Atk Auth API
  slug: open-tvarka-atk-api-auth-api
- collection_type: open
  name: Tvarka Atk Erasure API
  slug: open-tvarka-atk-api-erasure-api
- collection_type: open
  name: Tvarka Atk LTV API
  slug: open-tvarka-atk-api-ltv-api
- collection_type: open
  name: Tvarka Atk Pairing API
  slug: open-tvarka-atk-api-pairing-api
- collection_type: open
  name: Tvarka Atk Sign API
  slug: open-tvarka-atk-api-sign-api
- collection_type: open
  name: Tvarka ATK Tvarka ATK API API
  slug: open-tvarka-atk-api-tvarka-atk-api-api
- collection_type: open
  name: Tvarka ATK - QES Signing API (paid-tier addendum) Tvarka ATK QES Signing API (paid Tier Addendum) Tvarka ATK QES Signing API (paid Tier Addendum) API
  slug: open-tvarka-atk-api-tvarka-atk-qes-signing-api-paid-tier-addendum-api
- collection_type: open
  name: Tvarka Atk Validation API
  slug: open-tvarka-atk-api-validation-api
- collection_type: open
  name: Tvarka Atk Well Known API
  slug: open-tvarka-atk-api-well-known-api
common:
- group: auth
  href: https://artifacts.apis.io/tvarka/security/tvarka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvarka-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tvarka/capabilities/tvarka-capability-edges.yml
  title: Tvarka ATK API Business Capability Map
  type: CapabilityMap
  url: capabilities/tvarka-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.tvarka.pro/
- group: agent
  href: https://artifacts.apis.io/tvarka/agentic-access/tvarka-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tvarka-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tvarka/security/tvarka-atk-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvarka-atk-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tvarka/authentication/tvarka-atk-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tvarka-atk-api-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atk.tvarka.pro/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://atk.tvarka.pro/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://atk.tvarka.pro/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://atk.tvarka.pro/docs/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://tvarka.pro/kontaktai/
- group: start
  title: ''
  type: SignUp
  url: https://atk.tvarka.pro/docs/access/
- group: commercial
  title: ''
  type: Pricing
  url: https://atk.tvarka.pro/docs/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tvarka.pro/salygos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tvarka.pro/privatumas/
- group: build
  title: Authentication collection
  type: Postman
  url: https://atk.tvarka.pro/postman/auth.json
- group: build
  title: Signing and services collection
  type: Postman
  url: https://atk.tvarka.pro/postman/sign.json
- group: build
  href: https://artifacts.apis.io/tvarka/packages/tvarka-atk-api-packages.yml
  title: ''
  type: Packages
  url: packages/tvarka-atk-api-packages.yml
- group: build
  href: https://artifacts.apis.io/tvarka/packages/tvarka-atk-api-packages.yml
  title: ''
  type: SDKs
  url: packages/tvarka-atk-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/tvarka/well-known/tvarka-atk-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tvarka-atk-api-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tvarka/llms/tvarka-atk-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tvarka-atk-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/tvarka/mcp/tvarka-sign-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tvarka-sign-api-mcp.yml
- group: other
  href: https://artifacts.apis.io/tvarka/overlays/tvarka-atk-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tvarka-atk-api-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/tvarka/conformance/tvarka-atk-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tvarka-atk-api-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tvarka.pro/saugumas/
- group: design
  href: https://artifacts.apis.io/tvarka/errors/tvarka-atk-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tvarka-atk-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tvarka/lifecycle/tvarka-atk-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tvarka-atk-api-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://atk.tvarka.pro/status/
- group: operate
  title: ''
  type: Deprecation
  url: https://atk.tvarka.pro/docs/lifecycle/
- group: operate
  href: https://artifacts.apis.io/tvarka/changelog/tvarka-atk-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tvarka-atk-api-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://tvarka.pro/saugumas/
- group: auth
  href: https://artifacts.apis.io/tvarka/security/tvarka-atk-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tvarka-atk-api-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/tvarka/sandbox/tvarka-atk-api-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tvarka-atk-api-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tvarka/conventions/tvarka-atk-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tvarka-atk-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/tvarka/conventions/tvarka-atk-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tvarka-atk-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/tvarka/asyncapi/tvarka-atk-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tvarka-atk-api-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tvarka/data-model/tvarka-atk-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tvarka-atk-api-data-model.yml
- group: build
  href: https://artifacts.apis.io/tvarka/examples/tvarka-atk-api-examples.yml
  title: ''
  type: Examples
  url: examples/tvarka-atk-api-examples.yml
- group: operate
  href: https://artifacts.apis.io/tvarka/rate-limits/tvarka-atk-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tvarka-atk-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tvarka/plans/tvarka-atk-api-plans.yml
  title: ''
  type: Plans
  url: plans/tvarka-atk-api-plans.yml
- group: agent
  href: https://artifacts.apis.io/tvarka/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tvarka/arazzo/tvarka-atk-api-authenticate-eid-card.yml
  title: Authenticate a person with a Lithuanian eID card
  type: Arazzo
  url: arazzo/tvarka-atk-api-authenticate-eid-card.yml
- group: design
  href: https://artifacts.apis.io/tvarka/arazzo/tvarka-atk-api-sign-pades-document.yml
  title: Sign a PDF with a qualified electronic signature
  type: Arazzo
  url: arazzo/tvarka-atk-api-sign-pades-document.yml
- group: design
  href: https://artifacts.apis.io/tvarka/arazzo/tvarka-atk-api-timestamp-and-archive.yml
  title: Validate, timestamp and archive an existing signed document
  type: Arazzo
  url: arazzo/tvarka-atk-api-timestamp-and-archive.yml
- group: build
  href: https://artifacts.apis.io/tvarka/mcp/tvarka-sign-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tvarka-sign-api-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/tvarka/well-known/tvarka-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tvarka-security.txt
- group: other
  title: ''
  type: APIsJSON
  url: https://atk.tvarka.pro/apis.json
- group: agent
  href: https://artifacts.apis.io/tvarka/llms/tvarka-sign-api-llms.txt
  title: Tvarka Sign API (provider-published)
  type: LLMsTxt
  url: llms/tvarka-sign-api-llms.txt
- group: design
  href: https://artifacts.apis.io/tvarka/asyncapi/tvarka-sign-api-webhooks.yml
  title: Tvarka Sign API signing events
  type: Webhooks
  url: asyncapi/tvarka-sign-api-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tvarka/errors/tvarka-sign-api-problem-types.yml
  title: Tvarka Sign API RFC 9457 problem types
  type: ErrorCatalog
  url: errors/tvarka-sign-api-problem-types.yml
- group: start
  href: https://artifacts.apis.io/tvarka/sandbox/tvarka-sign-api-sandbox.yml
  title: Tvarka Sign API sandbox
  type: Sandbox
  url: sandbox/tvarka-sign-api-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tvarka/conventions/tvarka-sign-api-conventions.yml
  title: Tvarka Sign API conventions
  type: Conventions
  url: conventions/tvarka-sign-api-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tvarka/authentication/tvarka-sign-api-authentication.yml
  title: Tvarka Sign API authentication
  type: Authentication
  url: authentication/tvarka-sign-api-authentication.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://tvarka.pro/pagalba/
- group: other
  href: https://artifacts.apis.io/tvarka/overlays/tvarka-sign-api-openapi-overlay.yaml
  title: Tvarka Sign API overlay
  type: Overlay
  url: overlays/tvarka-sign-api-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/tvarka/data-model/tvarka-sign-api-data-model.yml
  title: Tvarka Sign API data model
  type: DataModel
  url: data-model/tvarka-sign-api-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tvarka/rate-limits/tvarka-sign-api-rate-limits.yml
  title: Tvarka Sign API rate limits
  type: RateLimits
  url: rate-limits/tvarka-sign-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tvarka/terms/tvarka-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tvarka-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tvarka/privacy/tvarka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tvarka-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/tvarka/deprecation/tvarka-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/tvarka-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/tvarka/compliance/tvarka-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tvarka-compliance.yml
- group: other
  href: https://artifacts.apis.io/tvarka/eligibility/tvarka-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tvarka-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tvarka/ai-preferences/tvarka-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tvarka-ai-preferences.yml
created: '2026-08-02'
description: A single REST API estate for Lithuanian eID authentication and qualified electronic signing (QES). The ATK API reads the Lithuanian identity card itself - physical smart-card reader or NFC phone tap - through one request, polling, webhook and metering model, and adds standalone validation, timestamping and long-term-validation (LTV)/archive trust services; contract 1.4.0 withdrew the short-lived Smart-ID and Mobile-ID passthrough, so the ATK surface is deliberately card-only. Hosted remote-method ceremonies moved to the separate Tvarka Sign API (sign-api.tvarka.pro), an orchestration contract with RFC 9457 problem details and a live, anonymously introspectable MCP server at /mcp. eIDAS-aligned and EU-resident, operated from Lithuania by Advokato M. Kiskio kontora INVENT and Socialiniai algoritmai, UAB, and priced per successful operation with no subscription or minimum.
finops:
- has_sources: true
  method: derived
  name: Tvarka ATK API Finops
  primary_unit: successful operation, excluding vat
  service_category: ''
  slug: tvarka-finops
  template: false
image: https://tvarka.pro/static/img/tvarka-logo-closer.53b2d1b2a9b0.svg
layout: provider
mcp_servers:
- description: Remote MCP server at sign-api.tvarka.pro over HTTP requiring an API key; 6 tools listed.
  name: Tvarka Sign
  slug: tvarka-sign
modified: '2026-09-16'
name: Tvarka ATK API
nav: Providers
network: true
overview: 'Tvarka ATK API publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Tvarka ATK API, Tvarka ATK QES Signing API (paid Tier Addendum) API, Tvarka Sign API, and 11 more. Tagged areas include Authentication, Digital Signature, eIDAS, QES, and Lithuania.


  The Tvarka ATK API catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Tvarka ATK API''s developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, pricing, and 56 more developer resources.'
plans:
- name: Tvarka ATK API Atk Api Plans
  plan_count: 3
  slug: tvarka-atk-api-plans
random_paper: 9
rate_limits:
- limit_count: 0
  name: Tvarka ATK API Atk Api Rate Limits
  slug: tvarka-atk-api-rate-limits
- limit_count: 1
  name: Tvarka ATK API Sign Api Rate Limits
  slug: tvarka-sign-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Tvarka ATK API API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 5
  slug: tvarka-rules
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.33
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.5
    catalog_earned_first_party: 12.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 63.5
    developer_ergonomics: 73.8
    discoverability: 80.0
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lithuania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tvarka/tvarka-atk-api-2026-08-17T082503.png
security:
- kind: authentication
  name: Tvarka ATK API Atk Api Authentication
  slug: tvarka-atk-api-authentication
  summary_line: http/apiKey · 3 schemes
- kind: authentication
  name: Tvarka ATK API Sign Api Authentication
  slug: tvarka-sign-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tvarka ATK API Atk Api Domain Security
  slug: tvarka-atk-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: domain-security
  name: Tvarka ATK API Domain Security
  slug: tvarka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tvarka ATK API Atk Api Vulnerability Disclosure
  slug: tvarka-atk-api-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 6
skills:
- name: Authenticate a person with a Lithuanian eID card
  slug: tvarka-atk-api-authenticate-with-eid
  url: https://artifacts.apis.io/tvarka/skills/tvarka-atk-api-authenticate-with-eid.md
- name: Erase request data on demand (GDPR)
  slug: tvarka-atk-api-erase-request-data
  url: https://artifacts.apis.io/tvarka/skills/tvarka-atk-api-erase-request-data.md
- name: Hand a card ceremony off to a phone over NFC
  slug: tvarka-atk-api-nfc-pairing-handoff
  url: https://artifacts.apis.io/tvarka/skills/tvarka-atk-api-nfc-pairing-handoff.md
- name: Sign a document with a qualified electronic signature
  slug: tvarka-atk-api-sign-document-qes
  url: https://artifacts.apis.io/tvarka/skills/tvarka-atk-api-sign-document-qes.md
- name: Validate, timestamp and archive a signed document
  slug: tvarka-atk-api-validate-timestamp-archive
  url: https://artifacts.apis.io/tvarka/skills/tvarka-atk-api-validate-timestamp-archive.md
- name: Collect qualified signatures from several people on one document
  slug: tvarka-sign-api-request-signatures
  url: https://artifacts.apis.io/tvarka/skills/tvarka-sign-api-request-signatures.md
slug: tvarka
tags:
- Authentication
- Digital Signature
- eIDAS
- QES
- Lithuania
- OpenAPI
- eID
- Smart-ID
- Mobile-ID
- NFC
- Timestamping
- LTV
- Webhook
- Identity
- Trust Services
- GDPR
website: https://www.tvarka.pro/
---
