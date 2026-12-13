---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: documented
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: superdocs-app Agentic Access
  operation_count: 82
  slug: superdocs-app-agentic-access
  summary_line: 82 operations · 44 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The account API from superdocs-app — 1 operation(s) for account.
  name: superdocs-app Account API
  slug: superdocs-app-account-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: The agents API from superdocs-app — 7 operation(s) for agents.
  name: superdocs-app Agents API
  slug: superdocs-app-agents-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The approval API from superdocs-app — 1 operation(s) for approval.
  name: superdocs-app Approval API
  slug: superdocs-app-approval-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The attachments API from superdocs-app — 4 operation(s) for attachments.
  name: superdocs-app Attachments API
  slug: superdocs-app-attachments-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The chat API from superdocs-app — 5 operation(s) for chat.
  name: superdocs-app Chat API
  slug: superdocs-app-chat-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The documents API from superdocs-app — 4 operation(s) for documents.
  name: superdocs-app Documents API
  slug: superdocs-app-documents-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The downloads API from superdocs-app — 1 operation(s) for downloads.
  name: superdocs-app Downloads API
  slug: superdocs-app-downloads-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from superdocs-app — 1 operation(s) for health.
  name: superdocs-app Health API
  slug: superdocs-app-health-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The jobs API from superdocs-app — 4 operation(s) for jobs.
  name: superdocs-app Jobs API
  slug: superdocs-app-jobs-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from superdocs-app — 39 operation(s) for mcp.
  name: superdocs-app MCP API
  slug: superdocs-app-mcp-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The promo API from superdocs-app — 2 operation(s) for promo.
  name: superdocs-app Promo API
  slug: superdocs-app-promo-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The sessions API from superdocs-app — 15 operation(s) for sessions.
  name: superdocs-app Sessions API
  slug: superdocs-app-sessions-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The templates API from superdocs-app — 4 operation(s) for templates.
  name: superdocs-app Templates API
  slug: superdocs-app-templates-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: 'The Typebar API: Universal Document AI API from superdocs-app — 1 operation(s) for typebar api: universal document ai.'
  name: 'superdocs-app Typebar API: Universal Document AI API'
  slug: superdocs-app-typebar-api-universal-document-ai-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The uploads API from superdocs-app — 3 operation(s) for uploads.
  name: superdocs-app Uploads API
  slug: superdocs-app-uploads-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The users API from superdocs-app — 7 operation(s) for users.
  name: superdocs-app Users API
  slug: superdocs-app-users-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from superdocs-app — 9 operation(s) for .well known.
  name: superdocs-app .well Known API
  slug: superdocs-app-well-known-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/superdocs-app/capabilities/superdocs-app-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/superdocs-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/superdocs-app/agentic-access/superdocs-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superdocs-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/superdocs-app/plans/superdocs-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superdocs-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/rules/superdocs-app-rules.yml
  title: ''
  type: Spectral
  url: rules/superdocs-app-rules.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/json-ld/superdocs-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superdocs-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/superdocs-app/vocabulary/superdocs-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superdocs-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/data-model/superdocs-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superdocs-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/superdocs-app/authentication/superdocs-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superdocs-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/errors/superdocs-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superdocs-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/conformance/superdocs-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superdocs-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superdocs-app/llms/superdocs-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superdocs-app-llms.txt
- group: other
  href: https://artifacts.apis.io/superdocs-app/a2a/superdocs-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/superdocs-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/superdocs-app/well-known/superdocs-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superdocs-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/superdocs-app/hosts/superdocs-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superdocs-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/superdocs-app/vendors/superdocs-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superdocs-app-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.typebar.ai/introduction/quickstart
- group: auth
  href: https://artifacts.apis.io/superdocs-app/security/superdocs-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superdocs-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://typebar.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.typebar.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.typebar.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://typebar.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://typebar.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://typebar.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/superdocs-app/terms/superdocs-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superdocs-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superdocs-app/privacy/superdocs-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superdocs-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superdocs-app/eligibility/superdocs-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superdocs-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superdocs-app/ai-preferences/superdocs-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superdocs-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/superdocs-app/data-license/superdocs-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superdocs-app-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://typebar.ai/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.typebar.ai/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.typebar.ai/.well-known/skills/index.json
created: '2026-10-31'
description: Typebar (formerly SuperDocs) provides an AI‑powered document editing platform that lets developers integrate document creation, editing, search and management via a REST API, MCP, or web editor. The service supports multi‑tenant and organization‑scoped operations, offering universal document AI backend (v2) with features like versioned editing, AI‑assisted suggestions, and secure access. It targets individuals and teams building AI‑driven applications that need to manipulate documents programmatically.
finops:
- has_sources: true
  method: derived
  name: superdocs-app Finops
  primary_unit: ''
  service_category: ''
  slug: superdocs-app-finops
  template: true
image: https://typebar.ai/images/og-image.png
json_schemas:
- name: AgentAdoptRequest
  property_count: 2
  slug: superdocs-app-agent-adopt-request
- name: AgentHandoffRequest
  property_count: 3
  slug: superdocs-app-agent-handoff-request
- name: AgentSignupRequest
  property_count: 5
  slug: superdocs-app-agent-signup-request
- name: AgentSignupResponse
  property_count: 9
  slug: superdocs-app-agent-signup-response
- name: AgentUpgradeRequest
  property_count: 1
  slug: superdocs-app-agent-upgrade-request
- name: AgentWhoamiResponse
  property_count: 6
  slug: superdocs-app-agent-whoami-response
- name: ApprovalRequest
  property_count: 5
  slug: superdocs-app-approval-request
- name: AsyncChatRequest
  property_count: 20
  slug: superdocs-app-async-chat-request
- name: Base64UploadRequest
  property_count: 4
  slug: superdocs-app-base64-upload-request
- name: Body_upload_attachment
  property_count: 2
  slug: superdocs-app-body-upload-attachment
- name: Body_upload_document_to_editor
  property_count: 3
  slug: superdocs-app-body-upload-document-to-editor
- name: Body_upload_inline_image
  property_count: 1
  slug: superdocs-app-body-upload-inline-image
- name: Body_upload_user_template
  property_count: 1
  slug: superdocs-app-body-upload-user-template
- name: DownloadUrlRequest
  property_count: 4
  slug: superdocs-app-download-url-request
- name: DownloadUrlResponse
  property_count: 6
  slug: superdocs-app-download-url-response
- name: ExportRequest
  property_count: 7
  slug: superdocs-app-export-request
- name: JobResponse
  property_count: 12
  slug: superdocs-app-job-response
- name: LargeExportEmailRequest
  property_count: 6
  slug: superdocs-app-large-export-email-request
- name: LimitIncreaseRequest
  property_count: 5
  slug: superdocs-app-limit-increase-request
- name: ProcessDocumentResponse
  property_count: 11
  slug: superdocs-app-process-document-response
- name: ProcessUploadRequest
  property_count: 5
  slug: superdocs-app-process-upload-request
- name: RedeemRequest
  property_count: 1
  slug: superdocs-app-redeem-request
- name: RedeemResponse
  property_count: 3
  slug: superdocs-app-redeem-response
- name: RevertResponse
  property_count: 11
  slug: superdocs-app-revert-response
- name: UniversalChatRequest
  property_count: 19
  slug: superdocs-app-universal-chat-request
- name: UploadUrlRequest
  property_count: 4
  slug: superdocs-app-upload-url-request
- name: UploadUrlResponse
  property_count: 6
  slug: superdocs-app-upload-url-response
- name: UserProfileResponse
  property_count: 14
  slug: superdocs-app-user-profile-response
- name: UserPromotionsResponse
  property_count: 2
  slug: superdocs-app-user-promotions-response
jsonld:
- class_count: 67
  name: Superdocs App Context
  property_count: 199
  slug: superdocs-app-context
layout: provider
modified: '2026-10-31'
name: superdocs-app
nav: Providers
network: true
overview: 'superdocs-app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Agents API, Approval API, and 14 more. Tagged areas include Artificial Intelligence, Document Editing, REST API, MCP, and Software-as-a-Service.


  The superdocs-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  superdocs-app''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, and 26 more developer resources.'
plans:
- name: superdocs-app Plans Pricing
  plan_count: 4
  slug: superdocs-app-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: superdocs-app Rate Limits
  slug: superdocs-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: superdocs-app API Rules
  rule_count: 58
  severity_counts:
    error: 42
    hint: 0
    info: 9
    warn: 7
  slug: superdocs-app-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.49
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 45.8
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/superdocs-app/superdocs-app-2026-11-03T144036.png
security:
- kind: authentication
  name: superdocs-app Authentication
  slug: superdocs-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: superdocs-app Domain Security
  slug: superdocs-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superdocs-app
tags:
- Artificial Intelligence
- Document Editing
- REST API
- MCP
- Software-as-a-Service
website: https://typebar.ai/
---
