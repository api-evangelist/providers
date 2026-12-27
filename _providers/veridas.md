---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 138
  human_in_the_loop: 1
  name: Veridas Agentic Access
  operation_count: 304
  slug: veridas-agentic-access
  summary_line: 304 operations · 138 acting · 1 human-in-the-loop
api_count: 14
apis:
- baseURL: https://api-work.eu.veri-das.com/vcsp
  baseurl_source: declared
  description: The assurance_methods API from Veridas, for assurance_methods.
  name: Veridas Assurance Methods API
  slug: veridas-assurance-methods-api
- baseURL: https://api-work.eu.veri-das.com
  baseurl_source: declared
  description: The Authentication API from Veridas, for authentication.
  name: Veridas Authentication API
  slug: veridas-authentication-api
- baseURL: https://api-work.eu.veri-das.com/vcsp
  baseurl_source: declared
  description: The authentication & identification API from Veridas, for authentication & identification.
  name: Veridas authentication & identification API
  slug: veridas-authentication-identification-api
- baseURL: https://api-work.eu.veri-das.com/dasface/
  baseurl_source: declared
  description: The Authenticity API from Veridas, for authenticity.
  name: Veridas Authenticity API
  slug: veridas-authenticity-api
- baseURL: https://[BOIDAS_URL]
  baseurl_source: declared
  description: The Authorization API from Veridas, for authorization.
  name: Veridas Authorization API
  slug: veridas-authorization-api
- baseURL: https://[BOIDAS_URL]
  baseurl_source: declared
  description: The Contextual data filters API from Veridas, for contextual data filters.
  name: Veridas Contextual data filters API
  slug: veridas-contextual-data-filters-api
- baseURL: https://[BOIDAS_URL]
  baseurl_source: declared
  description: The Contextual Data Prioritization API from Veridas, for contextual data prioritization.
  name: Veridas Contextual Data Prioritization API
  slug: veridas-contextual-data-prioritization-api
- baseURL: https://[LOGS_API_URL]
  baseurl_source: declared
  description: The Count API API from Veridas, for count api.
  name: Veridas Count API
  slug: veridas-count-api-api
- baseURL: https://api-work.eu.veri-das.com/vcsp
  baseurl_source: declared
  description: The credential_configurations API from Veridas, for credential_configurations.
  name: Veridas Credential Configurations API
  slug: veridas-credential-configurations-api
- baseURL: https://dasfacebond/api/v1
  baseurl_source: declared
  description: The Dasfacebond API from Veridas, for dasfacebond.
  name: Veridas Dasfacebond API
  slug: veridas-dasfacebond-api
- baseURL: https://api-work.eu.veri-das.com
  baseurl_source: declared
  description: The Dasfaceqr API from Veridas, for dasfaceqr.
  name: Veridas Dasfaceqr API
  slug: veridas-dasfaceqr-api
- baseURL: https://api-work.eu.veri-das.com/id-data-storage
  baseurl_source: declared
  description: The Download API from Veridas, for download.
  name: Veridas Download API
  slug: veridas-download-api
- baseURL: https://api.work.das-gate.com/public
  baseurl_source: declared
  description: Enrollment process.
  name: Veridas Enrollments API
  slug: veridas-enrollments-api
- baseURL: https://api-work.eu.veri-das.com/vss/
  baseurl_source: declared
  description: The files API from Veridas, for files.
  name: Veridas Files API
  slug: veridas-files-api
- baseURL: https://api-work.eu.veri-das.com/daspeak
  baseurl_source: declared
  description: The identification API from Veridas, for identification.
  name: Veridas Identification API
  slug: veridas-identification-api
- baseURL: https://api-work.eu.veri-das.com/dasface/
  baseurl_source: declared
  description: The Inemex API from Veridas, for inemex.
  name: Veridas Inemex API
  slug: veridas-inemex-api
- baseURL: https://api-work.eu.veri-das.com
  baseurl_source: declared
  description: The Keymaker API from Veridas, for keymaker.
  name: Veridas Keymaker API
  slug: veridas-keymaker-api
- baseURL: https://api-work.eu.veri-das.com
  baseurl_source: declared
  description: Documents to be signed
  name: Veridas Library Documents API
  slug: veridas-library-documents-api
- baseURL: https://api-work.eu.veri-das.com/id-data-storage
  baseurl_source: declared
  description: The List API from Veridas, for list.
  name: Veridas List API
  slug: veridas-list-api
- baseURL: https://api.work.das-gate.com/public
  baseurl_source: declared
  description: The Members API from Veridas, for members.
  name: Veridas Members API
  slug: veridas-members-api
- baseURL: https://api-work.eu.veri-das.com/vss/
  baseurl_source: declared
  description: The pipelines API from Veridas, for pipelines.
  name: Veridas Pipelines API
  slug: veridas-pipelines-api
- baseURL: https://[BOIDAS_URL]
  baseurl_source: declared
  description: The Reject reason API from Veridas, for reject reason.
  name: Veridas Reject reason API
  slug: veridas-reject-reason-api
- baseURL: https://[LOGS_API_URL]
  baseurl_source: declared
  description: The Search API API from Veridas, for search api.
  name: Veridas Search API
  slug: veridas-search-api-api
- baseURL: https://api-work.eu.veri-das.com/vss/
  baseurl_source: declared
  description: The sessions API from Veridas, for sessions.
  name: Veridas Sessions API
  slug: veridas-sessions-api
- baseURL: https://api-work.eu.veri-das.com
  baseurl_source: declared
  description: Contains information about a tenant and its settings
  name: Veridas Settings API
  slug: veridas-settings-api
- baseURL: https://api-work.eu.veri-das.com
  baseurl_source: declared
  description: Signature requests are used to send documents to be signed by one or more signers.
  name: Veridas Signature Request API
  slug: veridas-signature-request-api
- baseURL: https://api-work.eu.veri-das.com/daspeak
  baseurl_source: declared
  description: The similarity API from Veridas, for similarity.
  name: Veridas Similarity API
  slug: veridas-similarity-api
- baseURL: https://api-work.eu.veri-das.com/vss/
  baseurl_source: declared
  description: The streams API from Veridas, for streams.
  name: Veridas Streams API
  slug: veridas-streams-api
- baseURL: https://api-work.eu.veri-das.com/vcsp
  baseurl_source: declared
  description: The subscription API from Veridas, for subscription.
  name: Veridas Subscription API
  slug: veridas-subscription-api
- baseURL: https://api.work.das-gate.com/public
  baseurl_source: declared
  description: User subscription and accounts management.
  name: Veridas Subscriptions API
  slug: veridas-subscriptions-api
- baseURL: https://api-work.eu.veri-das.com/vcsp
  baseurl_source: declared
  description: The tags API from Veridas, for tags.
  name: Veridas Tags API
  slug: veridas-tags-api
- baseURL: https://api-work.eu.veri-das.com/vcsp
  baseurl_source: declared
  description: The task_management API from Veridas, for task_management.
  name: Veridas Task Management API
  slug: veridas-task-management-api
- baseURL: https://[BOIDAS_URL]
  baseurl_source: declared
  description: The User management API from Veridas, for user management.
  name: Veridas User management API
  slug: veridas-user-management-api
- baseURL: https://api-work.eu.veri-das.com/dasface/
  baseurl_source: declared
  description: The Verification API from Veridas, for verification.
  name: Veridas Verification API
  slug: veridas-verification-api
- baseURL: https://api-work.eu.veri-das.com/vcsp
  baseurl_source: declared
  description: The Alive API from Veridas, for alive.
  name: Veridas Alive API
  slug: veridas-alive-api
- baseURL: https://api-work.eu.veri-das.com
  baseurl_source: declared
  description: Events are used to notify the client about the status of the signature request.
  name: Veridas Events API
  slug: veridas-events-api
- baseURL: https://[BOIDAS_URL]
  baseurl_source: declared
  description: The Global checks API from Veridas, for global checks.
  name: Veridas Global checks API
  slug: veridas-global-checks-api
- baseURL: https://api-work.eu.veri-das.com/vcsp
  baseurl_source: declared
  description: Groups can be used to organize different library documents together, making it easier to manage related documents.
  name: Veridas Groups API
  slug: veridas-groups-api
- baseURL: https://[BOIDAS_URL]
  baseurl_source: declared
  description: The Main flow API from Veridas, for main flow.
  name: Veridas Main flow API
  slug: veridas-main-flow-api
- baseURL: https://api-work.eu.veri-das.com/dasface/
  baseurl_source: declared
  description: The Models API from Veridas, for models.
  name: Veridas Models API
  slug: veridas-models-api
- baseURL: https://[BOIDAS_URL]
  baseurl_source: declared
  description: The Validations collector API from Veridas, for validations collector.
  name: Veridas Validations collector API
  slug: veridas-validations-collector-api
- baseURL: https://[BOIDAS_URL]
  baseurl_source: declared
  description: The Webhook API from Veridas, for webhook.
  name: Veridas Webhook API
  slug: veridas-webhook-api
artifact_total: 114
common:
- group: agent
  href: https://artifacts.apis.io/veridas/agentic-access/veridas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veridas-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/veridas/rate-limits/veridas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veridas-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/veridas/rules/veridas-rules.yml
  title: ''
  type: Spectral
  url: rules/veridas-rules.yml
- group: design
  href: https://artifacts.apis.io/veridas/json-ld/veridas-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/veridas-context.jsonld
- group: design
  href: https://artifacts.apis.io/veridas/vocabulary/veridas-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veridas-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/veridas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/veridas/data-model/veridas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veridas-data-model.yml
- group: design
  href: https://artifacts.apis.io/veridas/components/veridas-components.yml
  title: ''
  type: Components
  url: components/veridas-components.yml
- group: operate
  href: https://artifacts.apis.io/veridas/changelog/veridas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/veridas-changelog.yml
- group: design
  href: https://artifacts.apis.io/veridas/conventions/veridas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veridas-conventions.yml
- group: start
  href: https://artifacts.apis.io/veridas/sandbox/veridas-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/veridas-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/veridas/lifecycle/veridas-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/veridas-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veridas/lifecycle/veridas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/veridas-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veridas/errors/veridas-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/veridas-error-codes.yml
- group: design
  href: https://artifacts.apis.io/veridas/errors/veridas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veridas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veridas/conformance/veridas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veridas-conformance.yml
- group: other
  href: https://artifacts.apis.io/veridas/overlays/veridas-boi-das-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/veridas-boi-das-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/veridas/llms/veridas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veridas-llms.txt
- group: build
  href: https://artifacts.apis.io/veridas/integrations/veridas-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/veridas-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/veridas/packages/veridas-packages.yml
  title: ''
  type: Packages
  url: packages/veridas-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://veridas.com/en/newsroom/
- group: auth
  href: https://artifacts.apis.io/veridas/authentication/veridas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veridas-authentication.yml
- group: auth
  href: https://artifacts.apis.io/veridas/security/veridas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veridas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veridas.com/en/
- group: start
  title: Veridas APIs
  type: DeveloperPortal
  url: https://veridas.com/en/apis/
- group: docs
  title: Product Documentation Hub (form-gated)
  type: Documentation
  url: https://veridas.com/en/access-product-doc-hub/
- group: docs
  title: Product Documentation Hub
  type: Documentation
  url: https://docs.veridas.com/
- group: build
  title: ''
  type: SDKs
  url: https://veridas.com/en/sdks/
- group: company
  title: ''
  type: Blog
  url: https://veridas.com/en/resources/filter/format:252/
- group: operate
  title: ''
  type: Support
  url: https://veridas.com/en/contact/
- group: auth
  title: ''
  type: Compliance
  url: https://veridas.com/en/compliance/
- group: auth
  title: ''
  type: Security
  url: https://veridas.com/en/information-security-policy/
- group: commercial
  title: Privacy Policy and Legal Notice
  type: PrivacyPolicy
  url: https://veridas.com/en/privacy-policy/
- group: company
  title: ''
  type: AboutUs
  url: https://veridas.com/en/about-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://es.linkedin.com/company/veridas
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCF6Brc4lIZfoEk_tB_UlIAQ
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/veridas
created: '2026-12-24'
description: Veridas is an identity verification (IDV) and biometrics company headquartered in Pamplona, Spain, operating since 2017 with 100% proprietary technology. Its platform covers document verification, facial and voice biometric authentication, presentation attack detection (PAD), injection attack detection (IAD), duplicate identity detection and the Nexus identity wallet, used for KYC, AMLR compliance, age verification and contact-center authentication in banking, telco, iGaming, crypto, insurance and healthcare. It exposes cloud REST APIs (including the Validas orchestration API) and Android, iOS and HTML SDKs, with technical documentation released through a form-gated Product Documentation Hub. Veridas has merged with Fourthline and now appears as part of the Fourthline Group.
image: https://veridas.com/wp-content/uploads/2021/09/logo-veridas-calidad.png
json_schemas:
- name: AliveResponse
  property_count: 1
  slug: veridas-alive-response
- name: allowlist
  property_count: 1
  slug: veridas-allowlist
- name: apikey
  property_count: 4
  slug: veridas-apikey
- name: apikeys
  property_count: 1
  slug: veridas-apikeys
- name: ApplePassbookCustomizationParameters
  property_count: 25
  slug: veridas-apple-passbook-customization-parameters
- name: AvailableTypes
  property_count: 1
  slug: veridas-available-types
- name: B64CredentialVerificationRequest
  property_count: 2
  slug: veridas-b64-credential-verification-request
- name: BinaryCredentialVerificationRequest
  property_count: 2
  slug: veridas-binary-credential-verification-request
- name: Body_create_signature_request_esign_v1_signature_request_post
  property_count: 12
  slug: veridas-body-create-signature-request-esign-v1-signature-request-post
- name: cloud-account
  property_count: 1
  slug: veridas-cloud-account
- name: clusteringSummary
  property_count: 8
  slug: veridas-clustering-summary
- name: CountResponse
  property_count: 0
  slug: veridas-count-response
- name: CredentialConfigurationUrnList
  property_count: 0
  slug: veridas-credential-configuration-urn-list
- name: CredentialInGroupReadList
  property_count: 6
  slug: veridas-credential-in-group-read-list
- name: CredentialRead
  property_count: 11
  slug: veridas-credential-read
- name: CredentialResponse
  property_count: 6
  slug: veridas-credential-response
- name: credentials-list
  property_count: 0
  slug: veridas-credentials-list
- name: Event
  property_count: 5
  slug: veridas-event
- name: FaceBatch
  property_count: 7
  slug: veridas-face-batch
- name: FileListResponse
  property_count: 7
  slug: veridas-file-list-response
- name: FormFieldResponse
  property_count: 11
  slug: veridas-form-field-response
- name: Gallery
  property_count: 7
  slug: veridas-gallery
- name: GroupUpdate
  property_count: 3
  slug: veridas-group-update
- name: Hash
  property_count: 0
  slug: veridas-hash
- name: IdAuthenticationResponse
  property_count: 1
  slug: veridas-id-authentication-response
- name: IdValidationResponse
  property_count: 1
  slug: veridas-id-validation-response
- name: IdentificationBatch
  property_count: 14
  slug: veridas-identification-batch
- name: IdentificationCred2CredsResponse
  property_count: 5
  slug: veridas-identification-cred2-creds-response
- name: Identification
  property_count: 13
  slug: veridas-identification
- name: IdentificationWav2CredsResponse
  property_count: 8
  slug: veridas-identification-wav2-creds-response
- name: IdentityVerificationResponse
  property_count: 1
  slug: veridas-identity-verification-response
- name: LibraryDocumentList
  property_count: 5
  slug: veridas-library-document-list
- name: LibraryDocument
  property_count: 9
  slug: veridas-library-document
- name: OCRResponse
  property_count: 1
  slug: veridas-ocrresponse
- name: OneToManyMatchingRequest
  property_count: 5
  slug: veridas-one-to-many-matching-request
- name: OperationMode
  property_count: 0
  slug: veridas-operation-mode
- name: OperationalModelMetadata
  property_count: 2
  slug: veridas-operational-model-metadata
- name: OperationalModel
  property_count: 3
  slug: veridas-operational-model
- name: PEPandAMLResponseMatch
  property_count: 1
  slug: veridas-pepand-amlresponse-match
- name: Percentage
  property_count: 0
  slug: veridas-percentage
- name: PostEventStartsAtEndsAt
  property_count: 4
  slug: veridas-post-event-starts-at-ends-at
- name: PostMember
  property_count: 0
  slug: veridas-post-member
- name: PostSingleOnboardingDeliver
  property_count: 8
  slug: veridas-post-single-onboarding-deliver
- name: PostSingleOnboardingNoDeliver
  property_count: 8
  slug: veridas-post-single-onboarding-no-deliver
- name: RawUnsignedCredentialGenerationParameters
  property_count: 1
  slug: veridas-raw-unsigned-credential-generation-parameters
- name: RejectReasonArrayResponse
  property_count: 1
  slug: veridas-reject-reason-array-response
- name: RejectReasonResponse
  property_count: 1
  slug: veridas-reject-reason-response
- name: ScoresResponse
  property_count: 1
  slug: veridas-scores-response
- name: SearchResponse
  property_count: 0
  slug: veridas-search-response
- name: SignatureRequest
  property_count: 22
  slug: veridas-signature-request
- name: Signature
  property_count: 15
  slug: veridas-signature
- name: SimilarityScoreWithAudioResponse
  property_count: 7
  slug: veridas-similarity-score-with-audio-response
- name: SimilarityScoreWithTwoAudiosResponse
  property_count: 10
  slug: veridas-similarity-score-with-two-audios-response
- name: StandardCredentialGenerationParameters
  property_count: 2
  slug: veridas-standard-credential-generation-parameters
- name: StreamKvsCreate
  property_count: 2
  slug: veridas-stream-kvs-create
- name: TagListGetResponse
  property_count: 6
  slug: veridas-tag-list-get-response
- name: Tag
  property_count: 0
  slug: veridas-tag
- name: UpdateIdentificationBatch
  property_count: 14
  slug: veridas-update-identification-batch
- name: UserResponse
  property_count: 16
  slug: veridas-user-response
- name: Verification
  property_count: 2
  slug: veridas-verification
jsonld:
- class_count: 120
  name: Veridas Context
  property_count: 83
  slug: veridas-context
layout: provider
modified: '2026-12-24'
name: Veridas
nav: Providers
network: true
overview: 'Veridas publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Assurance Methods API, Authentication API, authentication & identification API, and 39 more. Tagged areas include Company, Identity Verification, Biometrics, KYC, and Fraud Prevention.


  The Veridas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Veridas'' developer surface includes changelog, sandbox, authentication, documentation, engineering blog, support, YouTube channel, and 30 more developer resources.'
plans:
- name: Veridas Plans Pricing
  plan_count: 0
  slug: veridas-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Veridas Rate Limits
  slug: veridas-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Veridas API Rules
  rule_count: 51
  severity_counts:
    error: 29
    hint: 0
    info: 5
    warn: 17
  slug: veridas-rules
scopes:
- name: Veridas Scopes
  scope_count: 0
  slug: veridas-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.53
      facet: regulatory
      mean: 17.9
      score: 41.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.73
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 35.6
    contract_quality: 73.2
    developer_ergonomics: 52.9
    discoverability: 80.4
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
      callable: 81.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Veridas Authentication
  slug: veridas-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Veridas Domain Security
  slug: veridas-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: veridas-biometric-enroll-and-match
  slug: veridas-biometric-enroll-and-match
  url: https://artifacts.apis.io/veridas/skills/veridas-biometric-enroll-and-match.md
- name: veridas-esign-signature-request
  slug: veridas-esign-signature-request
  url: https://artifacts.apis.io/veridas/skills/veridas-esign-signature-request.md
- name: veridas-streaming-session
  slug: veridas-streaming-session
  url: https://artifacts.apis.io/veridas/skills/veridas-streaming-session.md
- name: veridas-voice-authentication
  slug: veridas-voice-authentication
  url: https://artifacts.apis.io/veridas/skills/veridas-voice-authentication.md
slug: veridas
tags:
- Company
- Identity Verification
- Biometrics
- KYC
- Fraud Prevention
- Document Verification
- Voice Biometrics
- Face Authentication
website: https://veridas.com/en/
---
