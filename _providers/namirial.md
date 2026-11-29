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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Namirial Agentic Access
  operation_count: 81
  slug: namirial-agentic-access
  summary_line: 81 operations · 40 acting
api_count: 3
apis:
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Access to authentication endpoints
  name: Namirial Auth API
  slug: namirial-auth-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Authorization API from Namirial — 2 operation(s) for authorization.
  name: Namirial Authorization API
  slug: namirial-authorization-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The AutomaticProfile API from Namirial — 1 operation(s) for automaticprofile.
  name: Namirial Automatic Profile API
  slug: namirial-automaticprofile-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage clients
  name: Namirial Clients API
  slug: namirial-clients-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage association between clients and instances
  name: Namirial Clients Instances API
  slug: namirial-clientsinstances-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage documents
  name: Namirial Documents API
  slug: namirial-documents-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Draft API from Namirial — 10 operation(s) for draft.
  name: Namirial Draft API
  slug: namirial-draft-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The DraftActivity API from Namirial — 1 operation(s) for draftactivity.
  name: Namirial Draft Activity API
  slug: namirial-draftactivity-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Envelope API from Namirial — 13 operation(s) for envelope.
  name: Namirial Envelope API
  slug: namirial-envelope-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The EnvelopeActivity API from Namirial — 2 operation(s) for envelopeactivity.
  name: Namirial Envelope Activity API
  slug: namirial-envelopeactivity-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The EnvelopeBulk API from Namirial — 7 operation(s) for envelopebulk.
  name: Namirial Envelope Bulk API
  slug: namirial-envelopebulk-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage eSignAnyWhere envelope
  name: Namirial Envelopes API
  slug: namirial-envelopes-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The File API from Namirial — 4 operation(s) for file.
  name: Namirial File API
  slug: namirial-file-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage instances
  name: Namirial Instances API
  slug: namirial-instances-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The License API from Namirial — 1 operation(s) for license.
  name: Namirial License API
  slug: namirial-license-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage connector organizations
  name: Namirial Organizations API
  slug: namirial-organizations-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage association between organizations and instances
  name: Namirial Organizations Instances API
  slug: namirial-organizationsinstances-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage process signature
  name: Namirial Processes API
  slug: namirial-processes-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The SealingCertificate API from Namirial — 1 operation(s) for sealingcertificate.
  name: Namirial Sealing Certificate API
  slug: namirial-sealingcertificate-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The System API from Namirial — 1 operation(s) for system.
  name: Namirial System API
  slug: namirial-system-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Team API from Namirial — 2 operation(s) for team.
  name: Namirial Team API
  slug: namirial-team-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Template API from Namirial — 6 operation(s) for template.
  name: Namirial Template API
  slug: namirial-template-api
artifact_total: 86
common:
- group: agent
  href: https://artifacts.apis.io/namirial/agentic-access/namirial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/namirial-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/namirial/plans/namirial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/namirial-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/namirial/rules/namirial-rules.yml
  title: ''
  type: Spectral
  url: rules/namirial-rules.yml
- group: design
  href: https://artifacts.apis.io/namirial/json-ld/namirial-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/namirial-context.jsonld
- group: design
  href: https://artifacts.apis.io/namirial/vocabulary/namirial-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/namirial-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/namirial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/namirial/data-model/namirial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/namirial-data-model.yml
- group: design
  href: https://artifacts.apis.io/namirial/components/namirial-components.yml
  title: ''
  type: Components
  url: components/namirial-components.yml
- group: operate
  href: https://artifacts.apis.io/namirial/changelog/namirial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/namirial-changelog.yml
- group: design
  href: https://artifacts.apis.io/namirial/conventions/namirial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/namirial-conventions.yml
- group: start
  href: https://artifacts.apis.io/namirial/sandbox/namirial-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/namirial-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/namirial/lifecycle/namirial-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/namirial-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/namirial/lifecycle/namirial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/namirial-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/namirial/errors/namirial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/namirial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/namirial/conformance/namirial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namirial-conformance.yml
- group: other
  href: https://artifacts.apis.io/namirial/overlays/namirial-connectors-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/namirial-connectors-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/namirial/llms/namirial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namirial-llms.txt
- group: other
  href: https://artifacts.apis.io/namirial/a2a/namirial-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/namirial-a2a.yml
- group: agent
  href: https://artifacts.apis.io/namirial/well-known/namirial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namirial-well-known.yml
- group: other
  href: https://artifacts.apis.io/namirial/hosts/namirial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namirial-hosts.yml
- group: build
  href: https://artifacts.apis.io/namirial/integrations/namirial-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/namirial-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/namirial/vendors/namirial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namirial-vendors.yml
- group: build
  href: https://artifacts.apis.io/namirial/packages/namirial-packages.yml
  title: ''
  type: SDKs
  url: packages/namirial-packages.yml
- group: build
  href: https://artifacts.apis.io/namirial/packages/namirial-packages.yml
  title: ''
  type: Packages
  url: packages/namirial-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.namirial.com/en/blog/trust/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.namirial.com/onboarding
- group: auth
  href: https://artifacts.apis.io/namirial/scopes/namirial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/namirial-scopes.yml
- group: auth
  href: https://artifacts.apis.io/namirial/authentication/namirial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/namirial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/namirial/security/namirial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namirial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.namirial.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.namirial.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.namirial.com/
- group: docs
  title: ''
  type: APIReference
  url: https://doc.namirial.com/connectors-apis/latest/
- group: operate
  title: ''
  type: Support
  url: https://servicedesk.namirial.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://www.namirial.com/en/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.namirial.com/en/news/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.namirial.com/
- group: auth
  title: ''
  type: Security
  url: https://www.namirial.com/en/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.namirial.com/en/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/namirial/
- group: other
  href: https://artifacts.apis.io/namirial/privacy/namirial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/namirial-privacy-policy.yml
created: '2026-10-18'
description: Namirial is a European digital trust services company and qualified trust service provider. Its own site describes products for customer identification and identity verification (Namirial Onboarding), electronic signatures, digital identity wallets (Wallet Gateway, Wallet App), and related trust and compliance services for large enterprises, SMEs and public administration. It publishes product documentation, developer SDK docs (Android, iOS, Windows) and a Connectors APIs reference.
finops:
- has_sources: true
  method: derived
  name: Namirial Finops
  primary_unit: subscription
  service_category: ''
  slug: namirial-finops
  template: false
image: https://www.namirial.com/wp-content/uploads/cropped-favicon-namirial-360x360.png
json_schemas:
- name: AuthorizationWhoAmIResponse
  property_count: 9
  slug: namirial-authorization-who-am-iresponse
- name: AutomaticProfileGetAllResponse
  property_count: 2
  slug: namirial-automatic-profile-get-all-response
- name: ClientInstance
  property_count: 2
  slug: namirial-client-instance
- name: CreateProcessDraftRequest
  property_count: 6
  slug: namirial-create-process-draft-request
- name: DraftActivityReplaceRequest
  property_count: 3
  slug: namirial-draft-activity-replace-request
- name: DraftCreateRequest
  property_count: 19
  slug: namirial-draft-create-request
- name: DraftFindRequest
  property_count: 4
  slug: namirial-draft-find-request
- name: DraftGetConfigurationResponse
  property_count: 16
  slug: namirial-draft-get-configuration-response
- name: DraftGetResponse
  property_count: 4
  slug: namirial-draft-get-response
- name: DraftSendResponse
  property_count: 2
  slug: namirial-draft-send-response
- name: DraftUpdateRequest
  property_count: 17
  slug: namirial-draft-update-request
- name: EnvelopeActivityDeleteRequest
  property_count: 1
  slug: namirial-envelope-activity-delete-request
- name: EnvelopeActivityReplaceRequest
  property_count: 3
  slug: namirial-envelope-activity-replace-request
- name: EnvelopeBulkFindRequest
  property_count: 8
  slug: namirial-envelope-bulk-find-request
- name: EnvelopeBulkGetResponse
  property_count: 2
  slug: namirial-envelope-bulk-get-response
- name: EnvelopeBulkRemindResponse
  property_count: 4
  slug: namirial-envelope-bulk-remind-response
- name: EnvelopeBulkRestartExpiredRequest
  property_count: 3
  slug: namirial-envelope-bulk-restart-expired-request
- name: EnvelopeBulkSendRequest
  property_count: 15
  slug: namirial-envelope-bulk-send-request
- name: EnvelopeBulkSendResponse
  property_count: 2
  slug: namirial-envelope-bulk-send-response
- name: EnvelopeDetailResponse
  property_count: 6
  slug: namirial-envelope-detail-response
- name: EnvelopeFindRequest
  property_count: 10
  slug: namirial-envelope-find-request
- name: EnvelopeGetConfigurationResponse
  property_count: 12
  slug: namirial-envelope-get-configuration-response
- name: EnvelopeGetResponse
  property_count: 7
  slug: namirial-envelope-get-response
- name: EnvelopeRemindResponse
  property_count: 4
  slug: namirial-envelope-remind-response
- name: EnvelopeRestartExpiredRequest
  property_count: 3
  slug: namirial-envelope-restart-expired-request
- name: EnvelopeSendRequest
  property_count: 15
  slug: namirial-envelope-send-request
- name: FileDeleteRequest
  property_count: 1
  slug: namirial-file-delete-request
- name: FilePrepareRequest
  property_count: 3
  slug: namirial-file-prepare-request
- name: FilePrepareResponse
  property_count: 2
  slug: namirial-file-prepare-response
- name: FileUploadResponse
  property_count: 1
  slug: namirial-file-upload-response
- name: GetProcessResponse
  property_count: 5
  slug: namirial-get-process-response
- name: InstanceNoId
  property_count: 5
  slug: namirial-instance-no-id
- name: Instance
  property_count: 6
  slug: namirial-instance
- name: LicenseGetResponse
  property_count: 5
  slug: namirial-license-get-response
- name: OrganizationInstance
  property_count: 2
  slug: namirial-organization-instance
- name: Organization
  property_count: 4
  slug: namirial-organization
- name: SealingCertificateGetAllResponse
  property_count: 1
  slug: namirial-sealing-certificate-get-all-response
- name: TeamGetAllResponse
  property_count: 1
  slug: namirial-team-get-all-response
- name: TeamReplaceRequest
  property_count: 1
  slug: namirial-team-replace-request
- name: TemplateCreateDraftRequest
  property_count: 1
  slug: namirial-template-create-draft-request
- name: TemplateFindRequest
  property_count: 2
  slug: namirial-template-find-request
- name: TemplateFindResponse
  property_count: 1
  slug: namirial-template-find-response
- name: TemplateGetConfigurationResponse
  property_count: 16
  slug: namirial-template-get-configuration-response
- name: TemplateGetElementsResponse
  property_count: 2
  slug: namirial-template-get-elements-response
- name: TemplateGetResponse
  property_count: 4
  slug: namirial-template-get-response
jsonld:
- class_count: 28
  name: Namirial Context
  property_count: 66
  slug: namirial-context
layout: provider
modified: '2026-10-18'
name: Namirial
nav: Providers
network: true
overview: 'Namirial publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Auth API, Authorization API, Automatic Profile API, and 19 more. Tagged areas include Company, Digital Trust, E-Signature, Identity Verification, and Digital Identity.


  The Namirial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Namirial''s developer surface includes changelog, sandbox, getting-started guide, authentication, documentation, API reference, support, and 34 more developer resources.'
plans:
- name: Namirial Plans Pricing
  plan_count: 3
  slug: namirial-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Namirial Rate Limits
  slug: namirial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Namirial API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 14
  slug: namirial-rules
scopes:
- name: Namirial Scopes
  scope_count: 5
  slug: namirial-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.21
  coverage:
    artifact_dirs: 41
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 73.2
    discoverability: 91.1
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/namirial/namirial-2026-11-03T135958.png
security:
- kind: authentication
  name: Namirial Authentication
  slug: namirial-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Namirial Domain Security
  slug: namirial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 10
skills:
- name: bulk-send
  slug: namirial-bulk-send
- name: download-signed-documents
  slug: namirial-download-signed-documents
- name: namirial-draft-lifecycle
  slug: namirial-draft-lifecycle
- name: manage-active-envelope
  slug: namirial-manage-active-envelope
- name: namirial-process-file-workflow
  slug: namirial-process-file-workflow
- name: namirial-retrieve-envelope-details
  slug: namirial-retrieve-envelope-details
- name: namirial-retrieve-template-information
  slug: namirial-retrieve-template-information
- name: send-document-for-signature
  slug: namirial-send-document-for-signature
- name: namirial-send-envelope-bulk
  slug: namirial-send-envelope-bulk
- name: send-from-template
  slug: namirial-send-from-template
slug: namirial
tags:
- Company
- Digital Trust
- E-Signature
- Identity Verification
- Digital Identity
- Trust Services
- Compliance
website: https://www.namirial.com/en/
---
