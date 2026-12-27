---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Fourthline Agentic Access
  operation_count: 43
  slug: fourthline-agentic-access
  summary_line: 43 operations · 24 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: AML API for sensitivity list and related operations.
  name: AML API
  slug: aml-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: Webhooks for event notifications.
  name: Webhooks API
  slug: webhooks-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: OAuth2 access tokens for the Identity Verification API v2, the AML API, and the QES API.
  name: Fourthline Authentication API
  slug: fourthline-authentication-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: Upload client data and documents for an Identity Verification API v2 workflow.
  name: Fourthline Client Data & Documents API
  slug: fourthline-client-data-documents-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: 'QES API. Endpoint paths use their own versions, including `/v1/` and `/v2/`. <br /><br />**Fourthline QTSP:** Get signature details → Authorize signature → Get signature status → Get signed document. '
  name: Fourthline Qualified Electronic Signature API
  slug: fourthline-qualified-electronic-signature-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: Download Identity Verification API v2 reports (JSON, ZIP, PDF, XML).
  name: Fourthline Reports API
  slug: fourthline-reports-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: 'AML API screening and monitoring. Paths keep their own versions: `/v2/clients`, `/v4/WatchlistAutomation`, and `/v1/verifications/{verificationId}/getpdfresult`. Use these endpoints whether the workfl'
  name: Fourthline Screening & Monitoring API
  slug: fourthline-screening-monitoring-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: AML API sensitivity list. Add, update, retrieve, and remove client profiles. Paths use `/v1/sensitivityList`.
  name: Fourthline Sensitivity List API
  slug: fourthline-sensitivity-list-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: Identity Verification API v2 workflow and product status.
  name: Fourthline Statuses API
  slug: fourthline-statuses-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: Configure a Sandbox outcome for an Identity Verification API v2 workflow.
  name: Fourthline Test Outcome API
  slug: fourthline-test-outcome-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: Start an Identity Verification API v2 workflow.
  name: Fourthline Workflow Execution API
  slug: fourthline-workflow-execution-api
- baseURL: https://api.ext-sandbox.fourthline.com
  baseurl_source: declared
  description: Create Identity Verification API v2 workflows and SDK sessions.
  name: Fourthline Workflow Setup API
  slug: fourthline-workflow-setup-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/fourthline/capabilities/fourthline-capability-edges.yml
  title: Fourthline Business Capability Map
  type: CapabilityMap
  url: capabilities/fourthline-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fourthline.com/terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/fourthline/agentic-access/fourthline-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fourthline-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fourthline/rules/fourthline-rules.yml
  title: ''
  type: Spectral
  url: rules/fourthline-rules.yml
- group: design
  href: https://artifacts.apis.io/fourthline/json-ld/fourthline-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fourthline-context.jsonld
- group: design
  href: https://artifacts.apis.io/fourthline/vocabulary/fourthline-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fourthline-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fourthline/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fourthline/data-model/fourthline-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fourthline-data-model.yml
- group: design
  href: https://artifacts.apis.io/fourthline/errors/fourthline-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fourthline-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fourthline/conformance/fourthline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fourthline-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fourthline/llms/fourthline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fourthline-llms.txt
- group: agent
  href: https://artifacts.apis.io/fourthline/well-known/fourthline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fourthline-well-known.yml
- group: other
  href: https://artifacts.apis.io/fourthline/hosts/fourthline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fourthline-hosts.yml
- group: other
  href: https://artifacts.apis.io/fourthline/vendors/fourthline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fourthline-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.fourthline.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fourthline.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.fourthline.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fourthline.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.fourthline.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fourthline.com/docs/getting-started/llms.txt
- group: auth
  href: https://artifacts.apis.io/fourthline/authentication/fourthline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fourthline-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fourthline/security/fourthline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fourthline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fourthline.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fourthline.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fourthline.com/reference
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fourthline.com/privacy-statement
created: '2026-12-02'
description: Fourthline provides AI‑driven digital identity verification and fraud detection solutions for banks and fintechs across Europe. Their platform automates KYC, AML screening, biometric verification, e‑ID, and electronic signatures, delivering 99.98% accuracy and full regulatory compliance. With headquarters in Amsterdam and an office in Barcelona, Fourthline serves major financial institutions, offering a suite of APIs for identity verification, document validation, and risk assessment.
image: https://framerusercontent.com/assets/rrpXia4ljnz3HwdGPD2DRiFTnw.png
json_schemas:
- name: AMLMessages
  property_count: 6
  slug: fourthline-amlmessages
- name: branch
  property_count: 0
  slug: fourthline-branch
- name: categories
  property_count: 0
  slug: fourthline-categories
- name: ClientDocumentBulkMetadata
  property_count: 1
  slug: fourthline-client-document-bulk-metadata
- name: ClientDocumentSignatureAppearance
  property_count: 4
  slug: fourthline-client-document-signature-appearance
- name: clientId
  property_count: 0
  slug: fourthline-client-id
- name: ConfirmSignatureRequest
  property_count: 1
  slug: fourthline-confirm-signature-request
- name: flowVariant
  property_count: 0
  slug: fourthline-flow-variant
- name: gender
  property_count: 0
  slug: fourthline-gender
- name: IdentityDocumentMetadata
  property_count: 9
  slug: fourthline-identity-document-metadata
- name: providerClientId
  property_count: 0
  slug: fourthline-provider-client-id
- name: SignatureAttemptAccepted
  property_count: 1
  slug: fourthline-signature-attempt-accepted
- name: SignatureDetailsResponse
  property_count: 7
  slug: fourthline-signature-details-response
- name: SignatureReportResponse
  property_count: 6
  slug: fourthline-signature-report-response
- name: verificationIdIDV
  property_count: 0
  slug: fourthline-verification-id-idv
- name: WorkflowJsonReport
  property_count: 11
  slug: fourthline-workflow-json-report
- name: WorkflowStatusProduct
  property_count: 5
  slug: fourthline-workflow-status-product
- name: WorkflowsV2WebhookEvent
  property_count: 4
  slug: fourthline-workflows-v2-webhook-event
jsonld:
- class_count: 39
  name: Fourthline Context
  property_count: 102
  slug: fourthline-context
layout: provider
modified: '2026-12-02'
name: Fourthline
nav: Providers
network: true
overview: 'Fourthline publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including AML API, Webhooks API, Authentication API, and 9 more. Tagged areas include Identity, Verification, KYC, AML, and Fintech.


  The Fourthline catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fourthline''s developer surface includes support, changelog, engineering blog, getting-started guide, authentication, documentation, API reference, and 19 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Fourthline API Rules
  rule_count: 62
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 23
  slug: fourthline-rules
scopes:
- name: Fourthline Scopes
  scope_count: 0
  slug: fourthline-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 52.8
    discoverability: 91.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fourthline/fourthline-2026-12-08T210618.png
security:
- kind: authentication
  name: Fourthline Authentication
  slug: fourthline-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Fourthline Domain Security
  slug: fourthline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fourthline
tags:
- Identity
- Verification
- KYC
- AML
- Fintech
website: https://www.fourthline.com/
---
