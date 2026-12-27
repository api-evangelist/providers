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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 344
  human_in_the_loop: 39
  name: CodeB Agentic Access
  operation_count: 654
  slug: codeb-io-agentic-access
  summary_line: 654 operations · 344 acting · 39 human-in-the-loop
api_count: 1
apis:
- baseURL: wss://phone.codeb.io/signal.ashx
  baseurl_source: declared
  description: The /signal.ashx WebSocket signaling channel (WebRTC/SIP call signaling and the codeb_control_v1 control channel) of the CodeB platform, published by Aloaha Limited as an AsyncAPI 3.0 document with de
  name: CodeB WebSocket Signaling
  slug: codeb-signaling-websocket
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Self-service account of the signed-in user: profile, password, passkeys, TOTP.'
  name: CodeB Account API
  slug: codeb-io-account-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'AI apps and agents act for a person after the person allows them, and prepare signing requests over MCP. Apps connect with the MCP sign-in (paste https://<host>/mcp, sign in, allow; OAuth 2.1 + PKCE, '
  name: CodeB AI Agents API
  slug: codeb-io-ai-agents-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Read-only bridge health passthroughs
  name: CodeB Bridge Health API
  slug: codeb-io-bridge-health-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Business wallet: company-held documents and credentials, employees and roles, relying parties and grants, share links, countersignatures and agent identities. Every call is scoped to one wallet with ?'
  name: CodeB Business Wallet API
  slug: codeb-io-business-wallet-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Verified name on the incoming-call screen (CodeB Wallet for Android): signed, key-bound caller statement, encrypted announcement in a 16-bit bucket; the server never sees a phone number.'
  name: CodeB Call Screening API
  slug: codeb-io-call-screening-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'CAMARA-compatible Number Verification and KYC Match answered from an EUDI wallet sign-in (PID) instead of the mobile network: identifies the person, not only the SIM. Guide: https://www.aloaha.com/cam'
  name: CodeB Camara Identity API
  slug: codeb-io-camara-identity-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Chat platform — DM, groups, file transfers, invitations
  name: CodeB Chat API
  slug: codeb-io-chat-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Email-to-chat channel (SMTP-in / IMAP)
  name: CodeB Chat Email API
  slug: codeb-io-chat-email-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'WhatsApp Business channel bridge: provider webhook into the tenant''s shared chat inbox, API-key send for back-office systems, and channel administration. Each tenant connects its own business account.'
  name: CodeB Chat Whatsapp API
  slug: codeb-io-chat-whatsapp-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Anonymous 'Chat with us' visitor widget
  name: CodeB Chat Widget API
  slug: codeb-io-chat-widget-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Public catalogue of the credential types a tenant issues: attestation schema records, generated rulebooks, trust list JWT, SD-JWT VC issuer metadata.'
  name: CodeB Credential Catalog API
  slug: codeb-io-credential-catalog-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Superuser API behind the wallet remote-signing section of the secrets console: settings, creation and secret reveal / rotation of the tenant''s wallet OAuth client.'
  name: CodeB Csc Rqes Admin API
  slug: codeb-io-csc-rqes-admin-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Remote signing for EU Digital Identity Wallets (Cloud Signature Consortium API v2.0.0.2 profile + its OAuth 2.0 authorization server). Electronic signatures (not advanced, not qualified) with a per-us
  name: CodeB Csc Rqes API
  slug: codeb-io-csc-rqes-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Classic Cloud Signature Consortium API v2.0.0.2 surface at https://<tenant>/csc/v2 for web pages and integrators: per-user signing credential, SAD authorization (SCAL 1 or SCAL 2 with passkey), hash a'
  name: CodeB Csc Signing API
  slug: codeb-io-csc-signing-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Data-subject and accountability endpoints: deletion requests, processing-record export, ISO/IEC TS 27560-shaped data agreements, consent receipts and per-subject access log.'
  name: CodeB Data Protection API
  slug: codeb-io-data-protection-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Client-side WebRTC diagnostic log collection; reading it back is admin-only.
  name: CodeB Diagnostics API
  slug: codeb-io-diagnostics-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: DID resolver (did:key, did:jwk, did:web, did:webvh) and this tenant's did:web documents.
  name: CodeB Did API
  slug: codeb-io-did-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Passport and ID card reading through CodeB Wallet. The server is the reading terminal (PACE/BAC, chip and active authentication, passive authentication against the CSCA master list and CRLs); the phon
  name: CodeB Emrtd API
  slug: codeb-io-emrtd-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'A fresh CodeB Wallet opens its own document-checked guest account: genuine passport or ID card read on an attested phone, e-mail address confirmed with a mailed code, one account per document and per '
  name: CodeB Emrtd Self Service API
  slug: codeb-io-emrtd-self-service-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Tenant admin console of the OpenID4VCI issuer: offers, card templates, display settings, images, issuer settings.'
  name: CodeB Eu Wallet Issuer Admin API
  slug: codeb-io-eu-wallet-issuer-admin-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: OpenID4VCI issuer — offer / token / credential / jwks / metadata
  name: CodeB Eu Wallet Issuer API
  slug: codeb-io-eu-wallet-issuer-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: OpenID4VP 1.0 + HAIP 1.0 verifier — vp-start / vp-request / vp-response
  name: CodeB Eu Wallet Verifier API
  slug: codeb-io-eu-wallet-verifier-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: IndexNow key hosting and URL submission so search engines learn about new or changed public pages of each tenant.
  name: CodeB Indexnow API
  slug: codeb-io-indexnow-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Tenant admin: outgoing webhooks, personal API keys, OIDC client wallet-claim policies, chat channel configuration.'
  name: CodeB Integrations Admin API
  slug: codeb-io-integrations-admin-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: EU List of Trusted Lists cache + anchor resolution
  name: CodeB Lotl API
  slug: codeb-io-lotl-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Tenant admin: conference media routing (SFU / mesh) and ICE policy.'
  name: CodeB Media Admin API
  slug: codeb-io-media-admin-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Read-only health, statistics and log views for tenant admins.
  name: CodeB Monitoring API
  slug: codeb-io-monitoring-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: EUDI §5f Network-Access-via-PID — scope=network_access, signed WiFi/APN configs
  name: CodeB Network Access API
  slug: codeb-io-network-access-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: OpenID Federation 1.0 — entity statement, trust chain
  name: CodeB Oidc Federation API
  slug: codeb-io-oidc-federation-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: OpenID Connect Provider — authorize/token/userinfo/discovery/JWKS
  name: CodeB Oidc Op API
  slug: codeb-io-oidc-op-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'PKI cards on phones (read/write and read-only PKI card): the administrator issues an empty card to a member''s CodeB Wallet; at a Windows PC with an NFC reader the phone then works as a smart card for '
  name: CodeB Pki Cards API
  slug: codeb-io-pki-cards-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Operator (superuser) endpoints: tenant onboarding, tenant list, certificates, web server logs.'
  name: CodeB Platform Operator API
  slug: codeb-io-platform-operator-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Property-Management inbox integration
  name: CodeB Pms API
  slug: codeb-io-pms-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Call recordings and transcripts, labels and public share links.
  name: CodeB Recordings Transcripts API
  slug: codeb-io-recordings-transcripts-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: RP verifier certificate CA (WRPAC-lite)
  name: CodeB Rp Cert API
  slug: codeb-io-rp-cert-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Browser sign-in and account recovery flows of the OIDC provider (password, passkey, TOTP second factor, magic link, onboarding claim, password reset).
  name: CodeB Sign In API
  slug: codeb-io-sign-in-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Signing requests by QR code for CodeB Wallet (sign-request.html): a signed-in user uploads PDFs, signs with the wallet and/or invites people by e-mail to sign one after another. The wallet side follow'
  name: CodeB Sign Request API
  slug: codeb-io-sign-request-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Calls, presence and devices for the WebPhone (signal.ashx).
  name: CodeB Signaling API
  slug: codeb-io-signaling-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Tenant admin — trunks, users, routes, ACL, whitelist
  name: CodeB Sip Admin API
  slug: codeb-io-sip-admin-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Single-use, short-lived softphone provisioning links, so SIP passwords do not have to be printed into QR codes.
  name: CodeB Sip Provisioning API
  slug: codeb-io-sip-provisioning-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Public website forms: spam-check challenge, self-service signup with e-mail activation, and the contact form. Passwords never leave the browser in clear; only a digest is sent.'
  name: CodeB Site Forms API
  slug: codeb-io-site-forms-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Smart cards on phones: hand-over of a Windows certificate and its key (wrapped for the phone''s attested hardware key) from the CodeB Key Storage Provider to CodeB Wallet, which then answers as a GIDS '
  name: CodeB Smartcard Rollout API
  slug: codeb-io-smartcard-rollout-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Credential status lists (W3C Bitstring Status List v1.0 and IETF Token Status List) for credentials issued by the tenant.
  name: CodeB Status List API
  slug: codeb-io-status-list-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Tenant admin: virtual numbers, outbound AI calls, trunk usage and fraud guard, aliases, tenant settings.'
  name: CodeB Telephony Admin API
  slug: codeb-io-telephony-admin-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Tenant operations for administrators: GDPR documentation fields, the superuser secrets vault, and backup/restore of the tenant''s file-based data to a WebDAV target.'
  name: CodeB Tenant Admin API
  slug: codeb-io-tenant-admin-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Tenant admin: user directory (create, delete, roles, profile, password, disable).'
  name: CodeB Tenant Users API
  slug: codeb-io-tenant-users-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Trust material: the tenant''s self-published Trusted List, tenant-to-tenant issuer trust, and the CSCA master list and CRLs the wallet uses for passport and ID card chip checks.'
  name: CodeB Trust API
  slug: codeb-io-trust-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: v1 REST — outbound AI, numbers, transcripts, routes, webhooks
  name: CodeB V1 Rest API
  slug: codeb-io-v1-rest-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: W3C VCDM 2.0 issue and verify, short share links for SD-JWT VCs, and portrait images referenced by credentials.
  name: CodeB Vc Tools API
  slug: codeb-io-vc-tools-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: '''Who am I speaking to?'' - a 6-digit code read out on any call, confirmed by the caller with an EUDI wallet. Page: https://www.aloaha.com/verify-caller.html'
  name: CodeB Verify Caller API
  slug: codeb-io-verify-caller-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Web Wallet backend: wallet attestation, short-lived session tokens and the end-to-end encrypted vault backup (the server stores ciphertext only).'
  name: CodeB Wallet Backend API
  slug: codeb-io-wallet-backend-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Wallet Provider role of a tenant for the CodeB Web Wallet: signed provider metadata, Wallet Unit Attestations (WUA) and Wallet Instance Attestations (WIA). Designed to follow the wallet-attestation pa'
  name: CodeB Wallet Provider API
  slug: codeb-io-wallet-provider-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Registration of the tenant as an EU Digital Identity Wallet relying party: public metadata and certificate views, and the admin flow that obtains registry-issued certificates. Designed to follow ARF 3'
  name: CodeB Wallet Registration API
  slug: codeb-io-wallet-registration-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Standardised /.well-known/* aliases
  name: CodeB Well Known API
  slug: codeb-io-well-known-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: 'Access-certificate CA for wallet-relying parties (modelled on ETSI TS 119 411-8; not assessed). Test and private use: software CA key (not in an HSM yet), this site''s own relying-party register (not a'
  name: CodeB Wrpac Ca API
  slug: codeb-io-wrpac-ca-api
artifact_total: 75
asyncapis:
- description: 'AsyncAPI 3.0 contract for the WebSocket half of CodeB Sovereign Communications'' /signal.ashx. Covers the full frame catalog (client to server and server to client), authentication paths a non-browser '
  name: CodeB /signal.ashx WebSocket signaling
  slug: codeb-io-signaling-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/codeb-io/well-known/codeb-io-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeb-io-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/codeb-io/agentic-access/codeb-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codeb-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/codeb-io/rate-limits/codeb-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codeb-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codeb-io/plans/codeb-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeb-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codeb-io/rules/codeb-io-rules.yml
  title: ''
  type: Spectral
  url: rules/codeb-io-rules.yml
- group: design
  href: https://artifacts.apis.io/codeb-io/json-ld/codeb-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codeb-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/codeb-io/vocabulary/codeb-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codeb-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codeb-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codeb-io/data-model/codeb-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codeb-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/codeb-io/cli/codeb-io-cli.yml
  title: ''
  type: CLI
  url: cli/codeb-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/codeb-io/changelog/codeb-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codeb-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/codeb-io/conventions/codeb-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/codeb-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/codeb-io/conventions/codeb-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codeb-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/codeb-io/sandbox/codeb-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/codeb-io-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/codeb-io/lifecycle/codeb-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/codeb-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codeb-io/lifecycle/codeb-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codeb-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codeb-io/errors/codeb-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codeb-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codeb-io/conformance/codeb-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codeb-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/codeb-io/overlays/codeb-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codeb-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codeb-io/llms/codeb-io-phone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codeb-io-phone-llms.txt
- group: agent
  href: https://artifacts.apis.io/codeb-io/llms/codeb-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codeb-io-llms.txt
- group: build
  href: https://artifacts.apis.io/codeb-io/mcp/codeb-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/codeb-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codeb-io/mcp/codeb-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codeb-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codeb-io/well-known/codeb-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeb-io-security.txt
- group: auth
  href: https://artifacts.apis.io/codeb-io/well-known/codeb-io-phone-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeb-io-phone-security.txt
- group: auth
  href: https://artifacts.apis.io/codeb-io/well-known/codeb-io-codeb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeb-io-codeb-security.txt
- group: agent
  href: https://artifacts.apis.io/codeb-io/well-known/codeb-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codeb-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/codeb-io/hosts/codeb-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/codeb-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/codeb-io/integrations/codeb-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/codeb-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/codeb-io/packages/codeb-io-packages.yml
  title: ''
  type: SDKs
  url: packages/codeb-io-packages.yml
- group: build
  href: https://artifacts.apis.io/codeb-io/packages/codeb-io-packages.yml
  title: ''
  type: Packages
  url: packages/codeb-io-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.codeb.io/
- group: auth
  href: https://artifacts.apis.io/codeb-io/authentication/codeb-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codeb-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/codeb-io/security/codeb-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codeb-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codeb-io/security/codeb-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeb-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codeb.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.codeb.io/manual/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.codeb.io/manual/installation.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.codeb.io/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://www.codeb.io/support.html
- group: operate
  title: ''
  type: Contact
  url: https://www.codeb.io/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codeb.io/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.codeb.io/manual/license.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.codeb.io/release-notes.html
- group: auth
  title: ''
  type: Security
  url: https://www.codeb.io/security.html
- group: other
  title: ''
  type: Downloads
  url: https://www.codeb.io/downloads.html
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.codeb.io/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codeb/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/AloahaSoft
created: '2026-12-24'
description: CodeB (CodeB Identity Solutions) is a sovereign, on-premises identity and communications platform from Aloaha Limited (Malta). It offers the CodeB Credential Provider V2 for passwordless Windows logon with NFC, TOTP, PKI smartcard and USB tokens, the self-hosted CodeB Conference WebRTC meeting platform with a browser softphone, Voice AI receptionist and REST API webhooks, an OpenID Connect single sign-on identity provider, and a browser Web SSO extension. Everything runs on the customer's own Windows and IIS servers with no third-party cloud dependency and can be deployed air-gapped.
image: https://www.codeb.io/og-image.png
json_schemas:
- name: CscRqesInfo
  property_count: 17
  slug: codeb-io-csc-rqes-info
- name: SignRequestSummary
  property_count: 14
  slug: codeb-io-sign-request-summary
- name: SignatureReport
  property_count: 5
  slug: codeb-io-signature-report
- name: SiteComplianceFields
  property_count: 38
  slug: codeb-io-site-compliance-fields
- name: SiteEudiRelyingPartyMetadata
  property_count: 13
  slug: codeb-io-site-eudi-relying-party-metadata
- name: SiteWaConfig
  property_count: 18
  slug: codeb-io-site-wa-config
jsonld:
- class_count: 90
  name: Codeb Io Context
  property_count: 451
  slug: codeb-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server "CodeB" (registry name io.codeb/signing, latest registry version 1.1.0) operated by Aloaha Limited on phone.codeb.io. It prepares and tracks PDF signing requests (people sig
  name: CodeB MCP Server
  slug: codeb-mcp-server
modified: '2026-12-24'
name: CodeB
nav: Providers
network: true
overview: 'CodeB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including WebSocket Signaling, Account API, AI Agents API, and 53 more. Tagged areas include Company, Identity, Passwordless Authentication, SSO, and OpenID Connect.


  The CodeB catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CodeB''s developer surface includes CLI, changelog, sandbox, engineering blog, authentication, documentation, getting-started guide, and 42 more developer resources.'
plans:
- name: CodeB Plans Pricing
  plan_count: 3
  slug: codeb-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: CodeB Rate Limits
  slug: codeb-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: CodeB API Rules
  rule_count: 71
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 17
  slug: codeb-io-rules
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 61.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.61
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 73.2
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 59.5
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
      marker_coverage: 0.0
      total: 55
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: CodeB Authentication
  slug: codeb-io-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: CodeB Domain Security
  slug: codeb-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: CodeB Vulnerability Disclosure
  slug: codeb-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: offer-a-wallet-card
  slug: codeb-io-offer-a-wallet-card
  url: https://artifacts.apis.io/codeb-io/skills/codeb-io-offer-a-wallet-card.md
- name: prepare-a-signing-request
  slug: codeb-io-prepare-a-signing-request
  url: https://artifacts.apis.io/codeb-io/skills/codeb-io-prepare-a-signing-request.md
- name: verify-a-signed-document
  slug: codeb-io-verify-a-signed-document
  url: https://artifacts.apis.io/codeb-io/skills/codeb-io-verify-a-signed-document.md
slug: codeb-io
tags:
- Company
- Identity
- Passwordless Authentication
- SSO
- OpenID Connect
- WebRTC
- Self-Hosted
- Smart Cards
website: https://www.codeb.io/
---
