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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 111
  human_in_the_loop: 4
  name: dotsy Agentic Access
  operation_count: 190
  slug: dotsy-ai-agentic-access
  summary_line: 190 operations · 111 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Your account, its workspaces and its API keys.
  name: dotsy Account API
  slug: dotsy-ai-account-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Upload, list and delete images, fonts and other files a site serves.
  name: dotsy Assets API
  slug: dotsy-ai-assets-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: 'The site brief: what the site is for, who it serves and how it should sound.'
  name: dotsy Brief API
  slug: dotsy-ai-brief-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Define the fields of a site's collections, edit field values in bulk and export items as CSV.
  name: dotsy Collections API
  slug: dotsy-ai-collections-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Read and write page bodies and other content files in a site's draft.
  name: dotsy Content API
  slug: dotsy-ai-content-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Connect custom domains to a site and check their status.
  name: dotsy Domains API
  slug: dotsy-ai-domains-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Review what changed in the draft, then publish it or discard it.
  name: dotsy Draft & publish API
  slug: dotsy-ai-draft-publish-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Read the submissions a site's forms have collected.
  name: dotsy Forms API
  slug: dotsy-ai-forms-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Start a site without an account using a guest token, then claim it later.
  name: dotsy Guest API
  slug: dotsy-ai-guest-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Bring an existing website into dotsy from its URL.
  name: dotsy Import API
  slug: dotsy-ai-import-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Poll long-running work (imports, bulk content writes, renames) by job id.
  name: dotsy Jobs API
  slug: dotsy-ai-jobs-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Invite people to a site and manage their roles.
  name: dotsy Members API
  slug: dotsy-ai-members-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: List a site's pages with their routes, titles and draft state.
  name: dotsy Pages API
  slug: dotsy-ai-pages-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Map URL paths to content, including redirects.
  name: dotsy Routes API
  slug: dotsy-ai-routes-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Create, list, read, update and delete sites.
  name: dotsy Sites API
  slug: dotsy-ai-sites-api
- baseURL: https://api.dotsy.ai
  baseurl_source: declared
  description: Bug reports and the support inbox. This is rolling out.
  name: dotsy Support API
  slug: dotsy-ai-support-api
artifact_total: 87
common:
- group: other
  href: https://artifacts.apis.io/dotsy-ai/capabilities/dotsy-ai-capability-edges.yml
  title: dotsy Business Capability Map
  type: CapabilityMap
  url: capabilities/dotsy-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dotsy-ai/agentic-access/dotsy-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dotsy-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dotsy-ai/plans/dotsy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dotsy-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dotsy-ai/rules/dotsy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/dotsy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/dotsy-ai/json-ld/dotsy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dotsy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/dotsy-ai/vocabulary/dotsy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dotsy-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dotsy-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dotsy-ai/data-model/dotsy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dotsy-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dotsy-ai/changelog/dotsy-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dotsy-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/dotsy-ai/errors/dotsy-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dotsy-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dotsy-ai/conformance/dotsy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dotsy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dotsy-ai/llms/dotsy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dotsy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/dotsy-ai/well-known/dotsy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dotsy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/dotsy-ai/hosts/dotsy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dotsy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/dotsy-ai/vendors/dotsy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dotsy-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dotsy.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://dotsy.ai/help
- group: operate
  title: ''
  type: Roadmap
  url: https://dotsy.ai/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dotsy.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://dotsy.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://dotsy.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://dotsy.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.dotsy.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.dotsy.ai`
- group: docs
  title: ''
  type: APIReference
  url: https://api.dotsy.ai/docs
- group: auth
  href: https://artifacts.apis.io/dotsy-ai/authentication/dotsy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dotsy-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dotsy-ai/security/dotsy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dotsy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dotsy.ai/
created: '2026-11-05'
description: dotsy is an agentic platform that enables users to build, edit, and publish their online presence using AI assistants like Claude, ChatGPT, or Cursor. It offers a free, no‑card service that integrates AI-driven website creation, content management, and publishing, positioning itself as a modern solution for personal and business web presence.
finops:
- has_sources: true
  method: derived
  name: dotsy Finops
  primary_unit: subscription
  service_category: ''
  slug: dotsy-ai-finops
  template: false
json_schemas:
- name: AccountMe
  property_count: 9
  slug: dotsy-ai-account-me
- name: AddCustomDomainRequest
  property_count: 2
  slug: dotsy-ai-add-custom-domain-request
- name: AddCustomDomainResponse
  property_count: 3
  slug: dotsy-ai-add-custom-domain-response
- name: AnalyzeSharedSectionResult
  property_count: 9
  slug: dotsy-ai-analyze-shared-section-result
- name: ApiKey
  property_count: 8
  slug: dotsy-ai-api-key
- name: ApplyChangesetBody
  property_count: 4
  slug: dotsy-ai-apply-changeset-body
- name: ApplyChangesetQueuedResponse
  property_count: 11
  slug: dotsy-ai-apply-changeset-queued-response
- name: ApplyChangesetResponse
  property_count: 9
  slug: dotsy-ai-apply-changeset-response
- name: AssetMeta
  property_count: 8
  slug: dotsy-ai-asset-meta
- name: AssetUploadResult
  property_count: 17
  slug: dotsy-ai-asset-upload-result
- name: BriefResponse
  property_count: 0
  slug: dotsy-ai-brief-response
- name: BulkPutAssetsRequest
  property_count: 1
  slug: dotsy-ai-bulk-put-assets-request
- name: BulkPutAssetsResponse
  property_count: 3
  slug: dotsy-ai-bulk-put-assets-response
- name: ClaimGuestSiteRequest
  property_count: 1
  slug: dotsy-ai-claim-guest-site-request
- name: ClaimGuestSiteResponse
  property_count: 2
  slug: dotsy-ai-claim-guest-site-response
- name: CollectionField
  property_count: 15
  slug: dotsy-ai-collection-field
- name: CollectionsSchema
  property_count: 2
  slug: dotsy-ai-collections-schema
- name: ConnectProviderRequest
  property_count: 1
  slug: dotsy-ai-connect-provider-request
- name: ConnectProviderResponse
  property_count: 3
  slug: dotsy-ai-connect-provider-response
- name: ContentRenameResponse
  property_count: 9
  slug: dotsy-ai-content-rename-response
- name: CreateSiteInviteRequest
  property_count: 3
  slug: dotsy-ai-create-site-invite-request
- name: CreateSiteInviteResponse
  property_count: 8
  slug: dotsy-ai-create-site-invite-response
- name: CreateSupportTicketRequest
  property_count: 7
  slug: dotsy-ai-create-support-ticket-request
- name: CreateTransferResponse
  property_count: 4
  slug: dotsy-ai-create-transfer-response
- name: CreateWorkspaceInviteResponse
  property_count: 10
  slug: dotsy-ai-create-workspace-invite-response
- name: CustomDomainConnectResponse
  property_count: 2
  slug: dotsy-ai-custom-domain-connect-response
- name: DraftStatusResponse
  property_count: 9
  slug: dotsy-ai-draft-status-response
- name: FormRecipientLink
  property_count: 4
  slug: dotsy-ai-form-recipient-link
- name: FormSubmissionList
  property_count: 3
  slug: dotsy-ai-form-submission-list
- name: FormSubmission
  property_count: 8
  slug: dotsy-ai-form-submission
- name: GetBoardResponse
  property_count: 7
  slug: dotsy-ai-get-board-response
- name: HelpfulSummaryResponse
  property_count: 4
  slug: dotsy-ai-helpful-summary-response
- name: ImportSiteRequest
  property_count: 10
  slug: dotsy-ai-import-site-request
- name: InvitePreview
  property_count: 9
  slug: dotsy-ai-invite-preview
- name: Job
  property_count: 6
  slug: dotsy-ai-job
- name: ListSuggestionsResponse
  property_count: 1
  slug: dotsy-ai-list-suggestions-response
- name: MonitorCheckinRequest
  property_count: 7
  slug: dotsy-ai-monitor-checkin-request
- name: OptimizeAssetsRequest
  property_count: 2
  slug: dotsy-ai-optimize-assets-request
- name: PagesList
  property_count: 5
  slug: dotsy-ai-pages-list
- name: ProductKitResponse
  property_count: 5
  slug: dotsy-ai-product-kit-response
- name: PutAssetRequest
  property_count: 7
  slug: dotsy-ai-put-asset-request
- name: ReapplyCustomDomainOauthResponse
  property_count: 2
  slug: dotsy-ai-reapply-custom-domain-oauth-response
- name: RequestFormRecipientConfirmResponse
  property_count: 2
  slug: dotsy-ai-request-form-recipient-confirm-response
- name: RouteRequest
  property_count: 12
  slug: dotsy-ai-route-request
- name: Route
  property_count: 16
  slug: dotsy-ai-route
- name: SearchPerformance
  property_count: 18
  slug: dotsy-ai-search-performance
- name: SetAccountOnboardingBody
  property_count: 11
  slug: dotsy-ai-set-account-onboarding-body
- name: SetItemStatusRequest
  property_count: 7
  slug: dotsy-ai-set-item-status-request
- name: ShareSectionRequest
  property_count: 11
  slug: dotsy-ai-share-section-request
- name: SiteMemberList
  property_count: 3
  slug: dotsy-ai-site-member-list
- name: Site
  property_count: 37
  slug: dotsy-ai-site
- name: StartGuestSiteRequest
  property_count: 2
  slug: dotsy-ai-start-guest-site-request
- name: StartGuestSiteResponse
  property_count: 5
  slug: dotsy-ai-start-guest-site-response
- name: SuggestionSummaryResponse
  property_count: 1
  slug: dotsy-ai-suggestion-summary-response
- name: SupportMineList
  property_count: 2
  slug: dotsy-ai-support-mine-list
- name: SupportReportRequest
  property_count: 19
  slug: dotsy-ai-support-report-request
- name: SupportTicketBulkUpdate
  property_count: 8
  slug: dotsy-ai-support-ticket-bulk-update
- name: SupportTicketUpdate
  property_count: 7
  slug: dotsy-ai-support-ticket-update
- name: TransferPreview
  property_count: 10
  slug: dotsy-ai-transfer-preview
- name: UpdateBriefRequest
  property_count: 0
  slug: dotsy-ai-update-brief-request
- name: WorkspacePlanView
  property_count: 9
  slug: dotsy-ai-workspace-plan-view
- name: WorkspaceViewsUsage
  property_count: 8
  slug: dotsy-ai-workspace-views-usage
jsonld:
- class_count: 120
  name: Dotsy Ai Context
  property_count: 316
  slug: dotsy-ai-context
layout: provider
modified: '2026-11-05'
name: dotsy
nav: Providers
network: true
overview: 'dotsy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Assets API, Brief API, and 13 more. Tagged areas include Company, Artificial Intelligence, Website Builder, No-Code, and Free.


  The dotsy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  dotsy''s developer surface includes changelog, support, pricing, engineering blog, documentation, API reference, authentication, and 21 more developer resources.'
plans:
- name: dotsy Plans Pricing
  plan_count: 4
  slug: dotsy-ai-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: dotsy API Rules
  rule_count: 62
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 20
  slug: dotsy-ai-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 49.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.86
  coverage:
    artifact_dirs: 33
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 36.6
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: dotsy Authentication
  slug: dotsy-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: dotsy Domain Security
  slug: dotsy-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: dotsy-ai-invite-member
  slug: dotsy-ai-invite-member
  url: https://artifacts.apis.io/dotsy-ai/skills/dotsy-ai-invite-member.md
- name: dotsy-ai-manage-notifications
  slug: dotsy-ai-manage-notifications
  url: https://artifacts.apis.io/dotsy-ai/skills/dotsy-ai-manage-notifications.md
slug: dotsy-ai
tags:
- Company
- Artificial Intelligence
- Website Builder
- No-Code
- Free
website: https://dotsy.ai/
---
