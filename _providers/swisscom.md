---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Swisscom Agentic Access
  operation_count: 12
  slug: swisscom-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 2
apis:
- description: Application-to-person SMS sending over the Swisscom messaging infrastructure with onward delivery to 260+ operators globally, including delivery-notification callbacks to a customer-supplied callbackU
  name: Swisscom Text Messaging (SMS) API
  slug: swisscom-text-messaging-api
- description: Two-factor authentication API that starts an SMS token validation flow against an MSISDN and then verifies the token the user received. This is Swisscom's own SMS-OTP product, not the CAMARA Number Ve
  name: Swisscom Phone Number Validation API
  slug: swisscom-phone-number-validation-api
- description: Inbound SMS API that exposes message inboxes so applications can receive texts from customers and build two-way messaging flows, alerting and device control alongside the outbound Text Messaging produ
  name: Swisscom Receive SMS API
  slug: swisscom-receive-sms-api
- description: Mobility Insights API returning estimated population density per 100m x 100m tile per hour across the whole of Switzerland, from yesterday back two years on a rolling window, with socio-demographic sp
  name: Swisscom Heatmaps API
  slug: swisscom-heatmaps-api
- description: Mobility Insights API returning a frequency distribution of observed dwell times per 500m x 500m tile per day across Switzerland, bucketed from 0-5 minutes up to 8-24 hours, for any day within a rolli
  name: Swisscom Dwell Times API
  slug: swisscom-dwell-times-api
- description: Mobility Insights API estimating the number of trips people make between two Swiss regions for weekdays and weekends over a full calendar month, including the share made by train, queryable by 1km til
  name: Swisscom Origin Destination API
  slug: swisscom-origin-destination-api
- description: Business/wholesale provisioning API covering the full NATEL go mobile subscription procurement lifecycle — activations, number portability, option and roaming configuration, SIM and eSIM ordering with
  name: Swisscom Smart Catalogs for NATEL go API
  slug: swisscom-smart-catalogs-natel-go-api
- description: 'OpenAI-compatible inference endpoints for chat, multimodal, audio, embedding, reasoning and guardrail models hosted by Swisscom on NVIDIA SuperPod infrastructure in Switzerland, including Meta Llama, '
  name: Swiss AI Platform Inference Endpoints API
  slug: swiss-ai-platform-inference-api
- description: REST API that looks up legal entities and their authorised signatories against Swiss federal and cantonal commercial registries and selected EU business registers, for KYB onboarding, compliance and d
  name: Swisscom Business Identity Validator API
  slug: swisscom-business-identity-validator-api
- description: Legacy Voice API cluster for controlling a Swisscom VoIP subscriber — placing and listing calls, managing call forwardings, simultaneous ringing and phonebooks, and subscribing to VoIP events. Secured
  name: Swisscom Voice VoIP API
  slug: swisscom-voice-voip-api
- description: Legacy Voice API for listing and retrieving recent voicemail messages for a Swisscom MSISDN, secured by OAuth 2.0 client-credentials or authorization-code grants. Documented as RAML-rendered HTML in t
  name: Swisscom Voice Mail API
  slug: swisscom-voice-mail-api
- baseURL: https://sign.swisscom.ch/system
  baseurl_source: declared
  description: Allows you to set up your process according to your needs, including adding documents, configuring invitees, setting signature options, and submitting the process for execution.
  name: 'Swisscom Process: create API'
  slug: swisscom-process-create-api
- baseURL: https://sign.swisscom.ch/system
  baseurl_source: declared
  description: Access process information and download signed or original documents once the signing is complete.
  name: 'Swisscom Process: read API'
  slug: swisscom-process-read-api
- baseURL: https://ais.swisscom.com/AIS-Server/rs/v1.0
  baseurl_source: contract
  description: The signatures API from Swisscom — 1 operation(s) for signatures.
  name: Swisscom Signatures API
  slug: swisscom-signatures-api
artifact_total: 28
asyncapis:
- description: ''
  name: Swisscom Messaging Webhooks
  slug: swisscom-messaging-webhooks
collections:
- collection_type: open
  name: All-in Signing Service REST Application
  slug: open-swisscom-all-in-signing-service
- collection_type: open
  name: Swisscom Sign Integration API
  slug: open-swisscom-sign-integration-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/swisscom/overview
- group: company
  title: ''
  type: Blog
  url: https://www.swisscom.ch/de/privatkunden/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.swisscom.ch/de/privatkunden/blog/feed/
- group: other
  href: https://artifacts.apis.io/swisscom/overlays/swisscom-sign-integration-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swisscom-sign-integration-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/swisscom/overlays/swisscom-all-in-signing-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swisscom-all-in-signing-service-overlay.yaml
- group: build
  href: https://artifacts.apis.io/swisscom/packages/swisscom-packages.yml
  title: ''
  type: Packages
  url: packages/swisscom-packages.yml
- group: build
  href: https://artifacts.apis.io/swisscom/packages/swisscom-packages.yml
  title: ''
  type: SDKs
  url: packages/swisscom-packages.yml
- group: build
  href: https://artifacts.apis.io/swisscom/cli/swisscom-cli.yml
  title: ''
  type: CLI
  url: cli/swisscom-cli.yml
- group: agent
  href: https://artifacts.apis.io/swisscom/well-known/swisscom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swisscom-well-known.yml
- group: agent
  href: https://artifacts.apis.io/swisscom/mcp/swisscom-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/swisscom-mcp.yml
- group: build
  href: https://artifacts.apis.io/swisscom/mcp/swisscom-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/swisscom-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/swisscom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/swisscom/llms/swisscom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swisscom-llms.txt
- group: design
  href: https://artifacts.apis.io/swisscom/conventions/swisscom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swisscom-conventions.yml
- group: design
  href: https://artifacts.apis.io/swisscom/data-model/swisscom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swisscom-data-model.yml
- group: design
  href: https://artifacts.apis.io/swisscom/errors/swisscom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swisscom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swisscom/lifecycle/swisscom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swisscom-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://trustservices.swisscom.com/en/support/developer-section/service-status
- group: operate
  href: https://artifacts.apis.io/swisscom/changelog/swisscom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swisscom-changelog.yml
- group: start
  href: https://artifacts.apis.io/swisscom/sandbox/swisscom-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/swisscom-sandbox.yml
- group: design
  href: https://artifacts.apis.io/swisscom/asyncapi/swisscom-messaging-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/swisscom-messaging-webhooks.yml
- group: design
  href: https://artifacts.apis.io/swisscom/conformance/swisscom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swisscom-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustservices.swisscom.com/en/esignature-hub/downloads-and-documents
- group: auth
  href: https://artifacts.apis.io/swisscom/security/swisscom-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/swisscom-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.swisscom.ch/en/about/security/bug-bounty.html
- group: build
  title: ''
  type: Postman
  url: https://github.com/SwisscomTrustServices/AIS-Postman-Samples
- group: docs
  title: ''
  type: APIReference
  url: https://sign.swisscom.ch/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://sign.swisscom.ch/docs/guide/getting-started
- group: operate
  title: ''
  type: Support
  url: https://trustservices.swisscom.com/en/support
- group: company
  title: ''
  type: Blog
  url: https://trustservices.swisscom.com/en/esignature-hub/trust-blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustservices.swisscom.com/en/privacypolicy
- group: start
  title: ''
  type: SignUp
  url: https://sign.swisscom.ch/cockpit/
- group: agent
  href: https://artifacts.apis.io/swisscom/agentic-access/swisscom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swisscom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/swisscom/security/swisscom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swisscom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swisscom/security/swisscom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swisscom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/swisscom/scopes/swisscom-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/swisscom-scopes.yml
- group: auth
  href: https://artifacts.apis.io/swisscom/authentication/swisscom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swisscom-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.swisscom.ch/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://digital.swisscom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sign.swisscom.ch/docs/
- group: auth
  title: ''
  type: Authentication
  url: https://digital.swisscom.com/resources/use-your-api-keys/oaut-introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swisscom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SwisscomTrustServices
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swisscom-api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swisscom
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://github.com/swisscom/bugbounty
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.swisscom.ch/.well-known/security.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://digital.swisscom.com/terms
- group: other
  title: ''
  type: OpenIDConfiguration
  url: https://sign.swisscom.ch/realms/swisscom-public/.well-known/openid-configuration
- group: other
  href: https://artifacts.apis.io/swisscom/compliance/swisscom-compliance.yml
  title: ''
  type: Attestations
  url: compliance/swisscom-compliance.yml
created: '2026-07-25'
description: 'Swisscom is Switzerland''s largest telecommunications provider and the incumbent mobile network operator, fixed-line carrier and IT services company for the Swiss market, majority-owned by the Swiss Confederation and also operating Fastweb in Italy. In the telecom value chain it is a facilities-based MNO that owns the radio access and core network, sells mobile, broadband, TV and enterprise IT, and monetises network-derived data. Its API posture is unusual for a European incumbent: alongside the expected partner-gated enterprise surface it runs a genuine first-party API marketplace at digital.swisscom.com listing ten productive API products (SMS, SMS token 2FA, inbound SMS, mobility heatmaps, dwell times, origin-destination, NATEL go smart catalogs, AI inference endpoints and a business identity validator) served from a live api.swisscom.com gateway, plus a separately maintained, actively released Swisscom Sign Integration API with a downloadable OpenAPI 3.1 document. The catch
  is that every API reference, key and spec beyond Swisscom Sign sits behind a Swisscom login and, for several products, a signed service contract — the marketplace is a storefront, not open documentation. On network APIs Swisscom was one of the 21 founding signatories of the GSMA Open Gateway Memorandum of Understanding in February 2023, but it publishes no CAMARA API, no Open Gateway developer portal and no callable network-API endpoint; developers who want SIM-swap or phone-verification signals from the Swisscom network have historically reached them through third-party channels such as IPification rather than from Swisscom directly. Its legacy developer programme (developer.swisscom.com, the Cloud Foundry Application Cloud, the swisscom-developer GitHub SDKs) is dead or redirected, and the older Messaging and Voice APIs are still documented only as RAML-rendered HTML in a GitHub wiki.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Swisscom
nav: Providers
network: true
overview: 'Swisscom publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Process: create API, Process: read API, Signatures API, and 11 more. Tagged areas include Telecommunications, Switzerland, Mobile Network Operator, Broadband, and Network APIs.


  The Swisscom catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Swisscom''s developer surface includes engineering blog, CLI, changelog, sandbox, API reference, getting-started guide, support, and 43 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Swisscom API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 9
  slug: swisscom-rules
scopes:
- name: Swisscom Scopes
  scope_count: 3
  slug: swisscom-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.97
      facet: regulatory
      mean: 20.4
      score: 46.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.68
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 61.4
    developer_ergonomics: 75.6
    discoverability: 83.9
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 46.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/swisscom/swisscom-2026-08-17T082213.png
security:
- kind: authentication
  name: Swisscom Authentication
  slug: swisscom-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Swisscom Domain Security
  slug: swisscom-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Swisscom Vulnerability Disclosure
  slug: swisscom-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Swisscom Trust Center
  slug: swisscom-trust-center
  summary_line: Qualified certification service provider under ZertES, Qualified trust service provider under eIDAS, Remote signature issuance conformity under ZertES
skill_count: 4
skills:
- name: Create an AdES signature with the Swisscom All-in Signing Service
  slug: swisscom-ais-sign-document-digests
- name: Audit and reconcile Swisscom Sign processes
  slug: swisscom-audit-and-reconcile-processes
- name: Draft a Swisscom Sign process and hand it to the Swisscom UI
  slug: swisscom-draft-and-hand-over-to-ui
- name: Invite a signer and complete a Swisscom Sign process
  slug: swisscom-invite-and-sign
slug: swisscom
tags:
- Telecommunications
- Switzerland
- Mobile Network Operator
- Broadband
- Network APIs
- Open Gateway
- Messaging
- SMS
- Voice
- Identity Verification
- Mobility Data
- Digital Signature
- eSIM
- Artificial Intelligence
website: https://www.swisscom.ch/
---
