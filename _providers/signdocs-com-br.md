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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: signdocs-com-br Agentic Access
  operation_count: 52
  slug: signdocs-com-br-agentic-access
  summary_line: 52 operations · 32 acting
api_count: 1
apis:
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Obtenção de tokens de acesso OAuth2.
  name: signdocs-com-br Authentication API
  phrasing_intents:
  - id: createToken
    intent: Get a client credentials access token
    question: How do I get a JWT access token for my client credentials?
  phrasing_ops: 1
  slug: signdocs-com-br-authentication-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Upload, confirmação e download de documentos vinculados a transações.
  name: signdocs-com-br Documents API
  phrasing_intents:
  - id: uploadDocument
    intent: Upload a document to a transaction
    question: How do I send a signed document to a transaction by base64?
  - id: presignDocumentUpload
    intent: Get a pre-signed S3 URL for a document
    question: How do I upload a large document to a transaction without sending it in the request body?
  - id: confirmDocumentUpload
    intent: Confirm a presigned document upload
    question: How do I confirm that a document uploaded to a presigned URL was saved?
  - id: downloadDocument
    intent: Get download links for a transaction's documents
    question: Where do I get links to download the original and signed documents?
  phrasing_ops: 4
  slug: signdocs-com-br-documents-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Envelopes para assinatura com múltiplos signatários. Um envelope agrupa sessões de assinatura sobre o mesmo documento, suportando fluxos paralelos ou sequenciais.
  name: signdocs-com-br Envelopes API
  phrasing_intents:
  - id: createEnvelope
    intent: Create an envelope for multiple signers
    question: How do I create an envelope that collects signatures from several signers?
  - id: getEnvelope
    intent: Get an envelope and its sessions
    question: What are the details of an envelope and the status of each signing session?
  - id: addEnvelopeSession
    intent: Add a signer to an envelope
    question: How do I add a new signatory to an envelope?
  - id: getEnvelopeCombinedStamp
    intent: Get the combined signed stamp of an envelope
    question: Where do I get the final PDF with all signatures combined?
  - id: cancelEnvelope
    intent: Cancel an envelope and its pending sessions
    question: How do I cancel an envelope so pending signers can't sign?
  phrasing_ops: 5
  slug: signdocs-com-br-envelopes-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Consulta de pacotes de evidência criptograficamente assinados.
  name: signdocs-com-br Evidence API
  phrasing_intents:
  - id: getEvidence
    intent: Get a transaction's evidence package
    question: Where can I get the evidence package for a transaction?
  phrasing_ops: 1
  slug: signdocs-com-br-evidence-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  conformant_ops: 2
  description: Verificação de disponibilidade e histórico de saúde da API.
  name: signdocs-com-br Health API
  phrasing_intents:
  - id: checkHealth
    intent: Check API and component health
    question: Is the API up and all its components working?
  - id: getHealthHistory
    intent: Get API health history
    question: What has been the API's uptime and incident history?
  phrasing_ops: 2
  slug: signdocs-com-br-health-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Preparação e conclusão de assinatura digital com certificado ICP-Brasil A1.
  name: signdocs-com-br Signing API
  phrasing_intents:
  - id: prepareSigning
    intent: Prepare a digital signature with a Brazilian A1 certificate
    question: How do I get the hash a Brazilian A1 certificate holder must sign?
  - id: completeSigning
    intent: Submit a digital signature
    question: How do I submit the raw signature a Brazilian A1 certificate generated?
  phrasing_ops: 2
  slug: signdocs-com-br-signing-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Sessões de assinatura (Assinatura Expressa). Abstração de alto nível que cria transação, etapas, documento e token de embed em uma única chamada. Retorna uma URL e clientSecret para integração via red
  name: signdocs-com-br Signing Sessions API
  phrasing_intents:
  - id: createSigningSession
    intent: Create a signing session
    question: How do I start a signing session for a document?
  - id: listSigningSessions
    intent: List signing sessions by status
    question: Which signing sessions are still active?
  - id: getSigningSession
    intent: Get a signing session's bootstrap data
    question: What do I need to embed a signing session in my app?
  - id: advanceSigningSession
    intent: Advance a signing session's step
    question: How do I move a signing session to the next step?
  - id: getSigningSessionStatus
    intent: Poll a signing session's status
    question: Has a signing session been completed yet?
  - id: cancelSigningSession
    intent: Cancel a signing session
    question: Can I cancel a signing session that hasn't been completed?
  - id: resendSigningSessionInvite
    intent: Re-send a signing session invite
    question: How do I resend the invite for a signing session that never arrived?
  - id: mintSigningSessionLink
    intent: Generate a new signing link for a session
    question: Can I get a fresh signing link for a session without creating a new transaction?
  phrasing_ops: 9
  slug: signdocs-com-br-signingsessions-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Listagem, início e conclusão de etapas de verificação de identidade.
  name: signdocs-com-br Steps API
  phrasing_intents:
  - id: listSteps
    intent: List the steps of an identity verification transaction
    question: What are the verification steps and their status for a transaction?
  - id: startStep
    intent: Start an identity verification step
    question: How do I kick off a biometric liveness check for a transaction?
  - id: completeStep
    intent: Submit data to complete an identity verification step
    question: How do I submit the OTP code to finish a verification step?
  phrasing_ops: 3
  slug: signdocs-com-br-steps-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Criação, consulta, cancelamento e finalização de transações de assinatura.
  name: signdocs-com-br Transactions API
  phrasing_intents:
  - id: createTransaction
    intent: Create a signature transaction
    question: How do I start an electronic signature transaction for a document?
  - id: listTransactions
    intent: List my tenant's signature transactions
    question: Which signature transactions has my tenant completed?
  - id: getTransaction
    intent: Get a signature transaction
    question: What are the steps and signer details of a transaction?
  - id: cancelTransaction
    intent: Cancel a pending signature transaction
    question: Can I cancel a signature transaction that hasn't finished yet?
  - id: finalizeTransaction
    intent: Finalize a signature transaction
    question: How do I generate the signed evidence package for a completed transaction?
  phrasing_ops: 5
  slug: signdocs-com-br-transactions-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Sessões de Confiança. Autenticação verificável para qualquer ação digital — sem necessidade de documento PDF. Mesma máquina de estado e mesmo pacote de evidências das SigningSessions, mas com `purpose
  name: signdocs-com-br Trust Sessions API
  phrasing_intents:
  - id: createTrustSession
    intent: Create a trust session for action authentication
    question: How do I create a trust session for a user to authenticate an action?
  - id: listTrustSessions
    intent: List trust sessions by status
    question: Which trust sessions are still active?
  - id: getTrustSession
    intent: Get bootstrap data for a trust session
    question: What action is a trust session authenticating?
  - id: advanceTrustSession
    intent: Advance a trust session through its steps
    question: How do I send an OTP code to complete a trust session?
  - id: getTrustSessionStatus
    intent: Poll the status of a trust session
    question: Has a trust session finished yet?
  - id: cancelTrustSession
    intent: Cancel an active trust session
    question: Can I cancel a trust session that is still active?
  - id: resendTrustSessionOtp
    intent: Re-send the OTP for a trust session
    question: How do I resend the OTP challenge for a trust session?
  phrasing_ops: 7
  slug: signdocs-com-br-trustsessions-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Gerenciamento de enrollment biométrico de usuários.
  name: signdocs-com-br Users API
  phrasing_intents:
  - id: enrollUsersBatch
    intent: Enroll many users in one request
    question: How do I bulk enroll employees with their photos in one request?
  - id: getEnrollment
    intent: Check a user's biometric enrollment
    question: Has a user been enrolled for liveness?
  - id: deleteEnrollment
    intent: Delete a user's biometric enrollment
    question: How do I delete a user's face enrollment for LGPD?
  - id: enrollUser
    intent: Enroll a user's biometric image
    question: How do I register a user's face for liveness?
  phrasing_ops: 4
  slug: signdocs-com-br-users-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Verificação pública de evidências de assinatura.
  name: signdocs-com-br Verification API
  phrasing_intents:
  - id: verifyDocument
    intent: Check whether a PDF has a digital signature
    question: Does this PDF contain a digital signature embedded in it?
  - id: verifyEnvelope
    intent: Check a multi-signer envelope
    question: Has a multi-signer envelope been completed?
  - id: verifyEvidence
    intent: Check a signature evidence
    question: Can a third party verify a signature transaction by its evidence ID?
  - id: getVerificationDownloads
    intent: Get download URLs for a signature evidence
    question: Where do I download the signed PDF and evidence package for a signature?
  phrasing_ops: 4
  slug: signdocs-com-br-verification-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Registro, listagem, remoção e teste de webhooks para notificações de eventos.
  name: signdocs-com-br Webhooks API
  phrasing_intents:
  - id: registerWebhook
    intent: Register a webhook endpoint
    question: How do I start receiving event notifications at my own HTTPS endpoint?
  - id: listWebhooks
    intent: List my tenant's webhooks
    question: Which webhook endpoints have I registered for event notifications?
  - id: deleteWebhook
    intent: Remove a webhook
    question: How do I stop event notifications being sent to an endpoint?
  - id: testWebhook
    intent: Send a test payload to a webhook
    question: Can I check that my webhook endpoint actually receives test notifications?
  phrasing_ops: 4
  slug: signdocs-com-br-webhooks-api
- baseURL: https://api.signdocs.com.br
  baseurl_source: declared
  description: Operações em grupos de documentos com múltiplos signatários.
  name: signdocs-com-br Document Groups API
  phrasing_intents:
  - id: generateCombinedStamp
    intent: Generate a combined stamp for a document group
    question: How do I get one PDF with all signatures combined into a visual stamp?
  phrasing_ops: 1
  slug: signdocs-com-br-document-groups-api
artifact_total: 62
asyncapis:
- description: ''
  name: Signdocs Com Br Webhooks
  slug: signdocs-com-br-webhooks
common:
- group: other
  href: https://artifacts.apis.io/signdocs-com-br/capabilities/signdocs-com-br-capability-edges.yml
  title: signdocs-com-br Business Capability Map
  type: CapabilityMap
  url: capabilities/signdocs-com-br-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signdocs-com-br/agentic-access/signdocs-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signdocs-com-br-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/signdocs-com-br/rate-limits/signdocs-com-br-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signdocs-com-br-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/signdocs-com-br/rules/signdocs-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/signdocs-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/signdocs-com-br/json-ld/signdocs-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signdocs-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/signdocs-com-br/vocabulary/signdocs-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signdocs-com-br-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signdocs-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signdocs-com-br/asyncapi/signdocs-com-br-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signdocs-com-br-webhooks.yml
- group: design
  href: https://artifacts.apis.io/signdocs-com-br/data-model/signdocs-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signdocs-com-br-data-model.yml
- group: design
  href: https://artifacts.apis.io/signdocs-com-br/conventions/signdocs-com-br-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/signdocs-com-br-conventions.yml
- group: design
  href: https://artifacts.apis.io/signdocs-com-br/conventions/signdocs-com-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signdocs-com-br-conventions.yml
- group: start
  href: https://artifacts.apis.io/signdocs-com-br/sandbox/signdocs-com-br-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/signdocs-com-br-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://signdocs.com.br/divulgacao-responsavel.html
- group: auth
  href: https://artifacts.apis.io/signdocs-com-br/authentication/signdocs-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signdocs-com-br-authentication.yml
- group: design
  href: https://artifacts.apis.io/signdocs-com-br/errors/signdocs-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signdocs-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signdocs-com-br/conformance/signdocs-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signdocs-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signdocs-com-br/llms/signdocs-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signdocs-com-br-llms.txt
- group: auth
  href: https://artifacts.apis.io/signdocs-com-br/well-known/signdocs-com-br-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signdocs-com-br-www-security.txt
- group: auth
  href: https://artifacts.apis.io/signdocs-com-br/well-known/signdocs-com-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signdocs-com-br-security.txt
- group: agent
  href: https://artifacts.apis.io/signdocs-com-br/well-known/signdocs-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signdocs-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/signdocs-com-br/hosts/signdocs-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signdocs-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/signdocs-com-br/vendors/signdocs-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signdocs-com-br-vendors.yml
- group: build
  href: https://artifacts.apis.io/signdocs-com-br/packages/signdocs-com-br-packages.yml
  title: ''
  type: SDKs
  url: packages/signdocs-com-br-packages.yml
- group: build
  href: https://artifacts.apis.io/signdocs-com-br/packages/signdocs-com-br-packages.yml
  title: ''
  type: Packages
  url: packages/signdocs-com-br-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signdocs.com.br/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signdocsbrasil
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.signdocs.com.br/guias/solucao-fornecedores.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.signdocs.com.br`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.signdocs.com.br/
- group: auth
  href: https://artifacts.apis.io/signdocs-com-br/security/signdocs-com-br-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signdocs-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signdocs-com-br/security/signdocs-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signdocs-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signdocs.com.br/
created: '2026-10-31'
description: Signdocs is a Brazilian digital signature platform that enables businesses and individuals to securely sign documents online. The service offers an API for integrating electronic signature capabilities into applications, supporting PDF, Word, and image formats. It provides features such as document tracking, audit trails, and compliance with Brazilian legal standards for electronic signatures. The platform aims to streamline contract workflows, reduce paperwork, and enhance security for digital transactions across various industries.
json_schemas:
- name: AddEnvelopeSessionRequest
  property_count: 8
  slug: signdocs-com-br-add-envelope-session-request
- name: AdvanceSessionRequest
  property_count: 16
  slug: signdocs-com-br-advance-session-request
- name: AdvanceSessionResponse
  property_count: 18
  slug: signdocs-com-br-advance-session-response
- name: CancelTransactionResponse
  property_count: 3
  slug: signdocs-com-br-cancel-transaction-response
- name: CombinedStampResponse
  property_count: 4
  slug: signdocs-com-br-combined-stamp-response
- name: CompleteSigningRequest
  property_count: 2
  slug: signdocs-com-br-complete-signing-request
- name: ConfirmDocumentResponse
  property_count: 4
  slug: signdocs-com-br-confirm-document-response
- name: CreateSigningSessionRequest
  property_count: 14
  slug: signdocs-com-br-create-signing-session-request
- name: CreateTransactionRequest
  property_count: 12
  slug: signdocs-com-br-create-transaction-request
- name: CreateTransactionResponse
  property_count: 9
  slug: signdocs-com-br-create-transaction-response
- name: DocumentDownloadResponse
  property_count: 7
  slug: signdocs-com-br-document-download-response
- name: DocumentUploadRequest
  property_count: 2
  slug: signdocs-com-br-document-upload-request
- name: DocumentUploadResponse
  property_count: 5
  slug: signdocs-com-br-document-upload-response
- name: EnrollmentRequest
  property_count: 4
  slug: signdocs-com-br-enrollment-request
- name: EnrollmentResponse
  property_count: 14
  slug: signdocs-com-br-enrollment-response
- name: EnrollmentStatusResponse
  property_count: 11
  slug: signdocs-com-br-enrollment-status-response
- name: EnvelopeVerificationResponse
  property_count: 13
  slug: signdocs-com-br-envelope-verification-response
- name: EvidenceResponse
  property_count: 6
  slug: signdocs-com-br-evidence-response
- name: FinalizeResponse
  property_count: 5
  slug: signdocs-com-br-finalize-response
- name: HealthHistoryResponse
  property_count: 7
  slug: signdocs-com-br-health-history-response
- name: HealthResponse
  property_count: 5
  slug: signdocs-com-br-health-response
- name: PrepareSigningRequest
  property_count: 1
  slug: signdocs-com-br-prepare-signing-request
- name: PrepareSigningResponse
  property_count: 4
  slug: signdocs-com-br-prepare-signing-response
- name: PresignRequest
  property_count: 2
  slug: signdocs-com-br-presign-request
- name: PresignResponse
  property_count: 6
  slug: signdocs-com-br-presign-response
- name: RegisterWebhookRequest
  property_count: 2
  slug: signdocs-com-br-register-webhook-request
- name: RegisterWebhookResponse
  property_count: 6
  slug: signdocs-com-br-register-webhook-response
- name: SigningCompleteResponse
  property_count: 3
  slug: signdocs-com-br-signing-complete-response
- name: StepCompleteRequest
  property_count: 14
  slug: signdocs-com-br-step-complete-request
- name: TokenRequest
  property_count: 6
  slug: signdocs-com-br-token-request
- name: TokenResponse
  property_count: 4
  slug: signdocs-com-br-token-response
- name: TransactionDetailResponse
  property_count: 16
  slug: signdocs-com-br-transaction-detail-response
- name: TransactionListResponse
  property_count: 3
  slug: signdocs-com-br-transaction-list-response
- name: WebhookListResponse
  property_count: 2
  slug: signdocs-com-br-webhook-list-response
- name: WebhookTestResponse
  property_count: 2
  slug: signdocs-com-br-webhook-test-response
jsonld:
- class_count: 89
  name: Signdocs Com Br Context
  property_count: 216
  slug: signdocs-com-br-context
layout: provider
modified: '2026-10-31'
name: signdocs-com-br
nav: Providers
network: true
overview: 'signdocs-com-br publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Documents API, Envelopes API, and 11 more. Tagged areas include Company, Digital Signature, Brazil, and Document Management.


  The signdocs-com-br catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  signdocs-com-br''s developer surface includes sandbox, authentication, getting-started guide, API reference, and 28 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 1
  name: signdocs-com-br Rate Limits
  slug: signdocs-com-br-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: signdocs-com-br API Rules
  rule_count: 18
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 3
  slug: signdocs-com-br-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.81
  coverage:
    artifact_dirs: 32
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 50.6
    discoverability: 71.4
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signdocs-com-br/signdocs-com-br-2026-11-03T143206.png
security:
- kind: authentication
  name: signdocs-com-br Authentication
  slug: signdocs-com-br-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: signdocs-com-br Domain Security
  slug: signdocs-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: signdocs-com-br Vulnerability Disclosure
  slug: signdocs-com-br-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: signdocs-com-br-envelopes-signing-workflow
  slug: signdocs-com-br-envelopes-signing-workflow
  url: https://artifacts.apis.io/signdocs-com-br/skills/signdocs-com-br-envelopes-signing-workflow.md
- name: signdocs-com-br-manage-webhooks
  slug: signdocs-com-br-manage-webhooks
  url: https://artifacts.apis.io/signdocs-com-br/skills/signdocs-com-br-manage-webhooks.md
- name: signdocs-com-br-signing-session-flow
  slug: signdocs-com-br-signing-session-flow
  url: https://artifacts.apis.io/signdocs-com-br/skills/signdocs-com-br-signing-session-flow.md
- name: signdocs-com-br-transactions-create-and-finalize
  slug: signdocs-com-br-transactions-create-and-finalize
  url: https://artifacts.apis.io/signdocs-com-br/skills/signdocs-com-br-transactions-create-and-finalize.md
- name: signdocs-com-br-upload-and-download-document
  slug: signdocs-com-br-upload-and-download-document
  url: https://artifacts.apis.io/signdocs-com-br/skills/signdocs-com-br-upload-and-download-document.md
slug: signdocs-com-br
tags:
- Company
- Digital Signature
- Brazil
- Document Management
website: https://signdocs.com.br/
---
