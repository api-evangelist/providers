---
access_model:
  confidence: medium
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
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 5
  name: Scrive Agentic Access
  operation_count: 45
  slug: scrive-agentic-access
  summary_line: 45 operations · 30 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://scrive.com/api/v2
  baseurl_source: declared
  description: The Access Control API from Scrive — 7 operation(s) for access control.
  name: Scrive Access Control API
  phrasing_intents:
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a group of users who can share access to documents?
  - id: getUserGroup
    intent: Get a user group
    question: What are the details of a user group I created?
  - id: listGroupUsers
    intent: List members of a user group
    question: Who belongs to a particular user group?
  - id: listAccessRoles
    intent: List a user's access roles
    question: Which access roles does a given user have?
  - id: grantAccessRole
    intent: Grant an access role to a user
    question: How do I give a user a new access role?
  - id: deleteAccessRole
    intent: Revoke an access role from a user
    question: How do I take away an access role from a user?
  - id: createFolder
    intent: Create a folder
    question: How do I create a folder to organize documents?
  - id: getFolder
    intent: View a folder
    question: What are the details of a folder I created?
  phrasing_ops: 9
  slug: scrive-access-control-api
- baseURL: https://scrive.com/api/v2
  baseurl_source: declared
  description: The Attachments API from Scrive — 9 operation(s) for attachments.
  name: Scrive Attachments API
  phrasing_intents:
  - id: setAttachments
    intent: Attach author files to a document
    question: How do I attach files to a document so the author can see them?
  - id: setFileToSignatory
    intent: Attach a file to a signatory
    question: How do I give one signatory a file to review before signing?
  - id: getMainFile
    intent: Download a document's main file
    question: How do I download the main document file?
  - id: getZip
    intent: Download all document files as a ZIP
    question: How do I download every file attached to a document in one ZIP?
  - id: listAttachments
    intent: List reusable attachments
    question: What reusable attachments have I uploaded?
  - id: newAttachment
    intent: Create a reusable attachment
    question: How do I upload a file so I can reuse it on many documents?
  - id: downloadAttachment
    intent: Download a reusable attachment
    question: How do I download an attachment I uploaded?
  - id: shareAttachment
    intent: Share or unshare a reusable attachment
    question: How do I share an attachment with someone?
  phrasing_ops: 9
  slug: scrive-attachments-api
- baseURL: https://scrive.com/api/v2
  baseurl_source: declared
  description: The Callbacks API from Scrive — 1 operation(s) for callbacks.
  name: Scrive Callbacks API
  phrasing_intents:
  - id: triggerCallback
    intent: Trigger a manual callback for a document
    question: Can I force a callback to my webhook URL for a document?
  phrasing_ops: 1
  slug: scrive-callbacks-api
- baseURL: https://scrive.com/api/v2
  baseurl_source: declared
  description: The Documents API from Scrive — 13 operation(s) for documents.
  name: Scrive Documents API
  phrasing_intents:
  - id: newDocument
    intent: Create a new e-sign document
    question: How do I create a new e-sign document from a file?
  - id: updateDocument
    intent: Update an existing e-sign document
    question: Can I change the text or layout of a document after creating it?
  - id: setFile
    intent: Set the main file of an e-sign document
    question: How do I replace the main file of an e-sign document?
  - id: appendFile
    intent: Append a PDF to an e-sign document
    question: Can I add another page to an e-sign document after it's created?
  - id: startDocument
    intent: Start the signing process
    question: How do I kick off the signing process for a document?
  - id: getDocument
    intent: Retrieve an e-sign document
    question: How do I view the full e-sign document?
  - id: getByShortId
    intent: Retrieve an e-sign document by short ID
    question: Can I find a document using its short ID?
  - id: listDocuments
    intent: List e-sign documents
    question: Which e-sign documents do I have?
  phrasing_ops: 13
  slug: scrive-documents-api
- baseURL: https://scrive.com/api/v2
  baseurl_source: declared
  description: The e-ID Authentication API from Scrive — 3 operation(s) for e-id authentication.
  name: Scrive e-ID Authentication API
  phrasing_intents:
  - id: setAuthToView
    intent: Require an e-ID method to view a document
    question: How do I make a signatory prove identity before viewing a document?
  - id: setAuthToSign
    intent: Require an e-ID method to sign
    question: Can I require a Nordic bank ID so the signer must authenticate with it?
  - id: setAuthToViewArchived
    intent: Require an e-ID method to view archived
    question: Can I require a signatory to authenticate before viewing an archived copy?
  phrasing_ops: 3
  slug: scrive-e-id-authentication-api
- baseURL: https://scrive.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Monitor API from Scrive — 1 operation(s) for monitor.
  name: Scrive Monitor API
  phrasing_intents:
  - id: monitorStatus
    intent: Check the monitor service status
    question: Is the document monitor service up and responding?
  phrasing_ops: 1
  slug: scrive-monitor-api
- baseURL: https://scrive.com/api/v2
  baseurl_source: declared
  description: The Signing API from Scrive — 7 operation(s) for signing.
  name: Scrive Signing API
  phrasing_intents:
  - id: remind
    intent: Remind signatories to sign a document
    question: How do I nudge signatories who haven't signed yet?
  - id: forward
    intent: Forward a signed document to someone
    question: Can I forward a signed document to a colleague?
  - id: restart
    intent: Restart a document from the beginning
    question: How do I start a document over from the beginning?
  - id: resend
    intent: Resend a signatory's invitation
    question: A signatory lost their invitation email, can I resend it?
  - id: getQrCode
    intent: Get a sign-link QR code for a signatory
    question: Can I generate a QR code so a signatory can sign on their phone?
  - id: signingData
    intent: Get signing data for a signatory
    question: What signing data does a signatory need to complete a document?
  - id: changeMobile
    intent: Change a signatory's mobile number
    question: A signatory changed their phone number, can I update it?
  phrasing_ops: 7
  slug: scrive-signing-api
- baseURL: https://scrive.com/api/v2
  baseurl_source: declared
  description: The Templates API from Scrive — 2 operation(s) for templates.
  name: Scrive Templates API
  phrasing_intents:
  - id: newFromTemplate
    intent: Create a document from a template
    question: How do I create a new document from a template?
  - id: cloneDocument
    intent: Clone an existing document
    question: Can I make a copy of an existing document?
  phrasing_ops: 2
  slug: scrive-templates-api
artifact_total: 26
collections:
- collection_type: open
  name: Scrive Document Access Control API
  slug: open-scrive-access-control-api
- collection_type: open
  name: Scrive Document Access Control Attachments API
  slug: open-scrive-attachments-api
- collection_type: open
  name: Scrive Document Access Control Callbacks API
  slug: open-scrive-callbacks-api
- collection_type: open
  name: Scrive Document Access Control Documents API
  slug: open-scrive-documents-api
- collection_type: open
  name: Scrive Document Access Control e-ID Authentication API
  slug: open-scrive-e-id-authentication-api
- collection_type: open
  name: Scrive Document Access Control Monitor API
  slug: open-scrive-monitor-api
- collection_type: open
  name: Scrive Document Access Control Signing API
  slug: open-scrive-signing-api
- collection_type: open
  name: Scrive Document Access Control Templates API
  slug: open-scrive-templates-api
- collection_type: open
  name: Scrive Document API
  slug: open-scrive
common:
- group: other
  href: https://artifacts.apis.io/scrive/capabilities/scrive-capability-edges.yml
  title: Scrive Business Capability Map
  type: CapabilityMap
  url: capabilities/scrive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrive/agentic-access/scrive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scrive/security/scrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scrive/authentication/scrive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrive-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scrive/scopes/scrive-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scrive-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scrive
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scrive
- group: company
  title: ''
  type: Website
  url: https://www.scrive.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.scrive.com/
- group: commercial
  href: https://artifacts.apis.io/scrive/plans/scrive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scrive/rate-limits/scrive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrive/finops/scrive-finops.yml
  title: ''
  type: FinOps
  url: finops/scrive-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.scrive.com/resources/knowledge-hub
created: '2026-07-03'
description: Scrive is a Nordic e-signature and digital identity (e-ID) platform for agreeing, signing, and verifying documents online. The Scrive Document API (eSign Online, Version 2) is a RESTful, JSON-over-HTTPS interface that creates, prepares, sends, and manages the full lifecycle of documents for electronic signing, with identity verification through Nordic and European e-ID methods including Swedish, Norwegian, and Finnish BankID, Danish MitID, Freja, and Smart-ID. Authentication uses OAuth2, OAuth 1.0, or personal access credentials; document status changes are delivered to consumers via HTTP callback (webhook) URLs. A separate Scrive eID Hub provides standalone identity authentication and signing.
finops:
- has_sources: true
  method: generated
  name: Scrive Finops
  primary_unit: ''
  service_category: E-Signature and Digital Identity
  slug: scrive-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scrive.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.scrive.com over HTTP.
  name: Scrive MCP Server
  slug: scrive
modified: '2026-07-03'
name: Scrive
nav: Providers
network: true
overview: 'Scrive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Access Control API, Attachments API, Callbacks API, and 5 more. Tagged areas include E-Signature, Digital Identity, eID, BankID, and MitID.


  The Scrive catalog on APIs.io includes 1 Spectral governance ruleset.


  Scrive''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Scrive Plans Pricing
  plan_count: 4
  slug: scrive-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Scrive Rate Limits
  slug: scrive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Scrive API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 2
  slug: scrive-rules
scopes:
- name: Scrive Scopes
  scope_count: 6
  slug: scrive-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.8
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.5
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scrive/scrive-2026-09-02T154619.png
security:
- kind: authentication
  name: Scrive Authentication
  slug: scrive-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Scrive Domain Security
  slug: scrive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scrive
tags:
- E-Signature
- Digital Identity
- eID
- BankID
- MitID
- Nordic
- Document Workflow
website: https://www.scrive.com
---
