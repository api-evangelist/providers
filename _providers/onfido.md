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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Onfido Agentic Access
  operation_count: 65
  slug: onfido-agentic-access
  summary_line: 65 operations · 25 acting
api_count: 1
apis:
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Addresses API from Onfido — 1 operation(s) for addresses.
  name: Onfido Addresses API
  slug: onfido-addresses-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Applicants API from Onfido — 3 operation(s) for applicants.
  name: Onfido Applicants API
  slug: onfido-applicants-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Checks API from Onfido — 4 operation(s) for checks.
  name: Onfido Checks API
  slug: onfido-checks-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Documents API from Onfido — 5 operation(s) for documents.
  name: Onfido Documents API
  slug: onfido-documents-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Electronic API from Onfido — 1 operation(s) for electronic.
  name: Onfido Electronic API
  slug: onfido-electronic-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Extractions API from Onfido — 1 operation(s) for extractions.
  name: Onfido Extractions API
  slug: onfido-extractions-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Live API from Onfido — 7 operation(s) for live.
  name: Onfido Live API
  slug: onfido-live-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Motion API from Onfido — 4 operation(s) for motion.
  name: Onfido Motion API
  slug: onfido-motion-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Photos API from Onfido — 6 operation(s) for photos.
  name: Onfido Photos API
  slug: onfido-photos-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Pings API from Onfido — 1 operation(s) for pings.
  name: Onfido Pings API
  slug: onfido-pings-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Repeat API from Onfido — 1 operation(s) for repeat.
  name: Onfido Repeat API
  slug: onfido-repeat-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Reports API from Onfido — 5 operation(s) for reports.
  name: Onfido Reports API
  slug: onfido-reports-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Results API from Onfido — 1 operation(s) for results.
  name: Onfido Results API
  slug: onfido-results-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Token API from Onfido — 1 operation(s) for token.
  name: Onfido Token API
  slug: onfido-token-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Watchlist API from Onfido — 4 operation(s) for watchlist.
  name: Onfido Watchlist API
  slug: onfido-watchlist-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Webhooks API from Onfido — 3 operation(s) for webhooks.
  name: Onfido Webhooks API
  slug: onfido-webhooks-api
- baseURL_template: https://api.{region}.onfido.com/v3.6
  baseurl_source: spec_template
  description: The Workflows API from Onfido — 8 operation(s) for workflows.
  name: Onfido Workflows API
  slug: onfido-workflows-api
artifact_total: 121
asyncapis:
- description: ''
  name: Onfido Webhooks
  slug: onfido-webhooks
collections:
- collection_type: open
  name: Onfido Addresses API
  slug: open-onfido-addresses-api
- collection_type: open
  name: Onfido Applicants API
  slug: open-onfido-applicants-api
- collection_type: open
  name: Onfido Webhooks
  slug: open-onfido-asyncapi
- collection_type: open
  name: Onfido Attempts API
  slug: open-onfido-attempts-api
- collection_type: open
  name: Onfido Cancel API
  slug: open-onfido-cancel-api
- collection_type: open
  name: Onfido Capture API
  slug: open-onfido-capture-api
- collection_type: open
  name: Onfido Captures API
  slug: open-onfido-captures-api
- collection_type: open
  name: Onfido Checks API
  slug: open-onfido-checks-api
- collection_type: open
  name: Onfido Complete API
  slug: open-onfido-complete-api
- collection_type: open
  name: Onfido Documents API
  slug: open-onfido-documents-api
- collection_type: open
  name: Onfido Download API
  slug: open-onfido-download-api
- collection_type: open
  name: Onfido Downloads API
  slug: open-onfido-downloads-api
- collection_type: open
  name: Onfido Electronic API
  slug: open-onfido-electronic-api
- collection_type: open
  name: Onfido Evidence API
  slug: open-onfido-evidence-api
- collection_type: open
  name: Onfido Extractions API
  slug: open-onfido-extractions-api
- collection_type: open
  name: Onfido Feedback API
  slug: open-onfido-feedback-api
- collection_type: open
  name: Onfido Files API
  slug: open-onfido-files-api
- collection_type: open
  name: Onfido Frame API
  slug: open-onfido-frame-api
- collection_type: open
  name: Onfido Live API
  slug: open-onfido-live-api
- collection_type: open
  name: Onfido Matches API
  slug: open-onfido-matches-api
- collection_type: open
  name: Onfido Monitors API
  slug: open-onfido-monitors-api
- collection_type: open
  name: Onfido Motion API
  slug: open-onfido-motion-api
- collection_type: open
  name: Onfido Photo API
  slug: open-onfido-photo-api
- collection_type: open
  name: Onfido Photos API
  slug: open-onfido-photos-api
- collection_type: open
  name: Onfido Pick API
  slug: open-onfido-pick-api
- collection_type: open
  name: Onfido Pings API
  slug: open-onfido-pings-api
- collection_type: open
  name: Onfido Repeat API
  slug: open-onfido-repeat-api
- collection_type: open
  name: Onfido Report API
  slug: open-onfido-report-api
- collection_type: open
  name: Onfido Reports API
  slug: open-onfido-reports-api
- collection_type: open
  name: Onfido Resend API
  slug: open-onfido-resend-api
- collection_type: open
  name: Onfido Restore API
  slug: open-onfido-restore-api
- collection_type: open
  name: Onfido Results API
  slug: open-onfido-results-api
- collection_type: open
  name: Onfido Resume API
  slug: open-onfido-resume-api
- collection_type: open
  name: Onfido Run API
  slug: open-onfido-run-api
- collection_type: open
  name: Onfido Runs API
  slug: open-onfido-runs-api
- collection_type: open
  name: Onfido Signatures API
  slug: open-onfido-signatures-api
- collection_type: open
  name: Onfido Signed API
  slug: open-onfido-signed-api
- collection_type: open
  name: Onfido Task API
  slug: open-onfido-task-api
- collection_type: open
  name: Onfido Tasks API
  slug: open-onfido-tasks-api
- collection_type: open
  name: Onfido Timeline API
  slug: open-onfido-timeline-api
- collection_type: open
  name: Onfido Token API
  slug: open-onfido-token-api
- collection_type: open
  name: Onfido Video API
  slug: open-onfido-video-api
- collection_type: open
  name: Onfido Videos API
  slug: open-onfido-videos-api
- collection_type: open
  name: Onfido Watchlist API
  slug: open-onfido-watchlist-api
- collection_type: open
  name: Onfido Webhooks API
  slug: open-onfido-webhooks-api
- collection_type: open
  name: Onfido Workflows API
  slug: open-onfido-workflows-api
common:
- group: agent
  href: https://artifacts.apis.io/onfido/agentic-access/onfido-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onfido-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/onfido/rules/onfido-rules.yml
  title: ''
  type: Spectral
  url: rules/onfido-rules.yml
- group: design
  href: https://artifacts.apis.io/onfido/json-ld/onfido-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onfido-context.jsonld
- group: design
  href: https://artifacts.apis.io/onfido/vocabulary/onfido-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onfido-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/onfido/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onfido/asyncapi/onfido-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/onfido-webhooks.yml
- group: design
  href: https://artifacts.apis.io/onfido/data-model/onfido-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onfido-data-model.yml
- group: operate
  href: https://artifacts.apis.io/onfido/changelog/onfido-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onfido-changelog.yml
- group: design
  href: https://artifacts.apis.io/onfido/errors/onfido-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onfido-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onfido/conformance/onfido-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onfido-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onfido/llms/onfido-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onfido-llms.txt
- group: other
  href: https://artifacts.apis.io/onfido/hosts/onfido-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onfido-hosts.yml
- group: build
  href: https://artifacts.apis.io/onfido/integrations/onfido-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/onfido-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onfido/vendors/onfido-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onfido-vendors.yml
- group: build
  href: https://artifacts.apis.io/onfido/packages/onfido-packages.yml
  title: ''
  type: Packages
  url: packages/onfido-packages.yml
- group: auth
  href: https://artifacts.apis.io/onfido/authentication/onfido-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onfido-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/onfido/plans/onfido-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onfido-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/onfido/rate-limits/onfido-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onfido-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onfido/finops/onfido-finops.yml
  title: ''
  type: FinOps
  url: finops/onfido-finops.yml
- group: company
  title: ''
  type: Website
  url: https://onfido.com
- group: other
  href: https://artifacts.apis.io/onfido/capabilities/onfido-capability-edges.yml
  title: Onfido Business Capability Map
  type: CapabilityMap
  url: capabilities/onfido-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/onfido/security/onfido-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onfido-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onfido
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onfido
- group: start
  title: Onfido Developer Portal | Onfido
  type: GettingStarted
  url: https://documentation.onfido.com/getting-started/
- group: operate
  title: Release notes | Onfido
  type: ChangeLog
  url: https://documentation.onfido.com/api/release-notes/
- group: design
  title: API versioning policy | Onfido
  type: Versioning
  url: https://documentation.onfido.com/api/api-versioning-policy/
- group: operate
  title: API v2 to v3.6 migration guide | Onfido
  type: Migrations
  url: https://documentation.onfido.com/api/api-v2-to-v3-migration-guide/
- group: auth
  title: API v2 to v3.6 migration guide | Onfido
  type: Authentication
  url: https://documentation.onfido.com/api/api-v2-to-v3-migration-guide/#authentication
- group: build
  title: Onfido Developer Portal | Onfido
  type: SDKs
  url: https://documentation.onfido.com/sdk/
- group: operate
  title: Home
  type: Support
  url: https://public.support.onfido.com/s/
- group: auth
  title: Security & Compliance | Onfido
  type: Security
  url: https://onfido.com/security/
- group: auth
  title: Certifications | Onfido
  type: Certifications
  url: https://onfido.com/company/certifications/
- group: company
  title: Resources | Onfido
  type: Blog
  url: https://onfido.com/resources-2/?category[]=6
- group: start
  title: Onfido
  type: Login
  url: https://dashboard.onfido.com/users/sign_in
- group: start
  title: Onfido
  type: Signup
  url: https://dashboard.onfido.com/users/sign_up?email=
- group: commercial
  title: Terms of Use | Onfido
  type: TermsOfService
  url: https://onfido.com/termsofuse/
- group: commercial
  title: Privacy | Onfido
  type: PrivacyPolicy
  url: https://onfido.com/privacy/
- group: company
  title: Our Partners | Onfido
  type: Partners
  url: https://onfido.com/company/partners/
coverage:
  checked: '2026-12-10'
  detail: API endpoints require authentication and return 403 on unauthenticated GET requests.
  evidence:
  - status: 403
    url: https://api.onfido.com/openapi.json
  reason: auth-required
  state: gated
created: '2024-11-07T00:00:00.000Z'
description: Onfido is a global identity verification and authentication company that helps businesses verify the identities of their customers. Using advanced technology such as facial recognition, document verification, and artificial intelligence, Onfido enables businesses to securely onboard customers, detect and prevent fraudulent activities, and ensure compliance with regulatory requirements.
finops:
- has_sources: false
  method: generated
  name: Onfido Finops
  primary_unit: request
  service_category: API
  slug: onfido-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onfido.png
json_schemas:
- name: Addresses list
  property_count: 1
  slug: onfido-addresses-list
- name: applicant_builder
  property_count: 9
  slug: onfido-applicant-builder
- name: applicant
  property_count: 13
  slug: onfido-applicant
- name: applicant_updater
  property_count: 9
  slug: onfido-applicant-updater
- name: Applicants list
  property_count: 1
  slug: onfido-applicants-list
- name: check_builder
  property_count: 13
  slug: onfido-check-builder
- name: check
  property_count: 17
  slug: onfido-check
- name: Checks list
  property_count: 1
  slug: onfido-checks-list
- name: complete_task_builder
  property_count: 1
  slug: onfido-complete-task-builder
- name: document
  property_count: 11
  slug: onfido-document
- name: document_uploader
  property_count: 8
  slug: onfido-document-uploader
- name: Documents list
  property_count: 1
  slug: onfido-documents-list
- name: extract_request
  property_count: 1
  slug: onfido-extract-request
- name: extraction
  property_count: 3
  slug: onfido-extraction
- name: id_photo
  property_count: 7
  slug: onfido-id-photo
- name: id_photo_uploader
  property_count: 2
  slug: onfido-id-photo-uploader
- name: Id Photos list
  property_count: 1
  slug: onfido-id-photos-list
- name: live_photo
  property_count: 7
  slug: onfido-live-photo
- name: live_photo_uploader
  property_count: 3
  slug: onfido-live-photo-uploader
- name: Live Photos list
  property_count: 1
  slug: onfido-live-photos-list
- name: live_video
  property_count: 8
  slug: onfido-live-video
- name: Live Videos list
  property_count: 1
  slug: onfido-live-videos-list
- name: motion_capture
  property_count: 7
  slug: onfido-motion-capture
- name: Motion Captures list
  property_count: 1
  slug: onfido-motion-captures-list
- name: repeat_attempts_list
  property_count: 5
  slug: onfido-repeat-attempts-list
- name: report
  property_count: 0
  slug: onfido-report
- name: Reports list
  property_count: 1
  slug: onfido-reports-list
- name: results_feedback
  property_count: 4
  slug: onfido-results-feedback
- name: sdk_token_builder
  property_count: 4
  slug: onfido-sdk-token-builder
- name: sdk_token
  property_count: 1
  slug: onfido-sdk-token
- name: TaskItem
  property_count: 6
  slug: onfido-task-item
- name: task
  property_count: 8
  slug: onfido-task
- name: timeline_file_reference
  property_count: 2
  slug: onfido-timeline-file-reference
- name: watchlist_monitor_builder
  property_count: 3
  slug: onfido-watchlist-monitor-builder
- name: Watchlist monitor matches list
  property_count: 1
  slug: onfido-watchlist-monitor-matches-list
- name: watchlist_monitor_matches_updater
  property_count: 2
  slug: onfido-watchlist-monitor-matches-updater
- name: watchlist_monitor
  property_count: 7
  slug: onfido-watchlist-monitor
- name: Watchlist monitors list
  property_count: 1
  slug: onfido-watchlist-monitors-list
- name: webhook_builder
  property_count: 5
  slug: onfido-webhook-builder
- name: webhook_resend
  property_count: 1
  slug: onfido-webhook-resend
- name: webhook
  property_count: 8
  slug: onfido-webhook
- name: webhook_updater
  property_count: 5
  slug: onfido-webhook-updater
- name: Webhooks list
  property_count: 1
  slug: onfido-webhooks-list
- name: workflow_run_builder
  property_count: 8
  slug: onfido-workflow-run-builder
- name: workflow_run
  property_count: 15
  slug: onfido-workflow-run
jsonld:
- class_count: 120
  name: Onfido Context
  property_count: 192
  slug: onfido-context
layout: provider
modified: '2026-09-16'
name: Onfido
nav: Providers
network: true
overview: 'Onfido publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Addresses API, Applicants API, Checks API, and 14 more. Tagged areas include Authentication, Identity, Verification, Identity Verification, and KYC.


  The Onfido catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Onfido''s developer surface includes changelog, authentication, getting-started guide, support, engineering blog, signup flow, and 33 more developer resources.'
plans:
- name: Onfido Plans Pricing
  plan_count: 3
  slug: onfido-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Onfido Rate Limits
  slug: onfido-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Onfido API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 5
  slug: onfido-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 17.9
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.53
  coverage:
    artifact_dirs: 37
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 75.3
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 42.9
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/onfido/onfido-2026-06-20T190718.png
security:
- kind: authentication
  name: Onfido Authentication
  slug: onfido-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Onfido Domain Security
  slug: onfido-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: onfido-checks-create-and-retrieve
  slug: onfido-checks-create-and-retrieve
  url: https://artifacts.apis.io/onfido/skills/onfido-checks-create-and-retrieve.md
- name: onfido-create-and-retrieve-applicant
  slug: onfido-create-and-retrieve-applicant
  url: https://artifacts.apis.io/onfido/skills/onfido-create-and-retrieve-applicant.md
- name: onfido-documents-workflow
  slug: onfido-documents-workflow
  url: https://artifacts.apis.io/onfido/skills/onfido-documents-workflow.md
- name: onfido-webhook-management
  slug: onfido-webhook-management
  url: https://artifacts.apis.io/onfido/skills/onfido-webhook-management.md
slug: onfido
tags:
- Authentication
- Identity
- Verification
- Identity Verification
- KYC
- Document Verification
- Biometrics
website: https://onfido.com
---
