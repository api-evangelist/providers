---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 228
  human_in_the_loop: 9
  name: Cavuno Agentic Access
  operation_count: 392
  slug: cavuno-com-agentic-access
  summary_line: 392 operations · 228 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Report a problem an AI agent hit with the API, CLI, MCP server or SDK (Agent Feedback Protocol v0.1).
  name: Cavuno Agent feedback API
  slug: cavuno-com-agent-feedback-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Typed Board homepage analytics: overview metrics and traffic tables.'
  name: Cavuno Analytics API
  slug: cavuno-com-analytics-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Read your account audit-log entries.
  name: Cavuno Audit logs API
  slug: cavuno-com-audit-logs-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Named Backfill rules, company sources, and aggregate progress for collecting jobs into a Board.
  name: Cavuno Backfill API
  slug: cavuno-com-backfill-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Your account's platform subscription, entitlements, checkout, upgrade, and Stripe Connect status.
  name: Cavuno Billing API
  slug: cavuno-com-billing-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, update, and delete blog authors.
  name: Cavuno Blog authors API
  slug: cavuno-com-blog-authors-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, publish, and delete blog posts, and run batched post operations.
  name: Cavuno Blog posts API
  slug: cavuno-com-blog-posts-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, update, and delete blog tags.
  name: Cavuno Blog tags API
  slug: cavuno-com-blog-tags-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Candidates registered on your board: list, view, delete.'
  name: Cavuno Candidates API
  slug: cavuno-com-candidates-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, update, and delete job categories, and manage their aliases.
  name: Cavuno Categories API
  slug: cavuno-com-categories-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, update, and delete companies attached to jobs.
  name: Cavuno Companies API
  slug: cavuno-com-companies-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Coupons and promotion codes on your connected Stripe account.
  name: Cavuno Coupons API
  slug: cavuno-com-coupons-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: XML feeds of your published jobs for job aggregators (Indeed, Jooble, Careerjet, Jora, Jobrapido, or a custom format), and the Cavuno distribution opt-in.
  name: Cavuno Distribution API
  slug: cavuno-com-distribution-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Add, list, remove, and verify custom domains and email sender domains, and manage the development origins where sign-in may complete while you test a self-hosted frontend.
  name: Cavuno Domains API
  slug: cavuno-com-domains-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Customize the subject, preview text, and body of the emails your board sends.
  name: Cavuno Email templates API
  slug: cavuno-com-email-templates-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Employer job-posting subscriptions on your board.
  name: Cavuno Employer subscriptions API
  slug: cavuno-com-employer-subscriptions-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Employers on your board: list, view, company claims, and memberships.'
  name: Cavuno Employers API
  slug: cavuno-com-employers-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Bulk job imports: upload, map fields, confirm, and track progress.'
  name: Cavuno Imports API
  slug: cavuno-com-imports-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Read and answer the support conversations your board receives, and manage inbox settings.
  name: Cavuno Inbox API
  slug: cavuno-com-inbox-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Search-indexing and analytics-reporting integrations.
  name: Cavuno Integrations API
  slug: cavuno-com-integrations-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, renew, and accept account invitations.
  name: Cavuno Invitations API
  slug: cavuno-com-invitations-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Recurring XML job feeds pulled from a URL on a schedule: connect, map fields, re-detect, and track runs.'
  name: Cavuno Job feeds API
  slug: cavuno-com-job-feeds-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, update, and publish jobs.
  name: Cavuno Jobs API
  slug: cavuno-com-jobs-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Read marketing-email consent decisions off the board user records, and withdraw on request.
  name: Cavuno Marketing permissions API
  slug: cavuno-com-marketing-permissions-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, update, and delete job markets, and manage their aliases.
  name: Cavuno Markets API
  slug: cavuno-com-markets-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Upload and manage logos and other binary assets.
  name: Cavuno Media API
  slug: cavuno-com-media-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: List, update, suspend, and remove team members, and read roles and permissions.
  name: Cavuno Members API
  slug: cavuno-com-members-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Track long-running asynchronous operations.
  name: Cavuno Operations API
  slug: cavuno-com-operations-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Current operator identity: Board binding, actor type, live role, and effective permissions/scopes.'
  name: Cavuno Operator API
  slug: cavuno-com-operator-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Intro copy on category and location pages: retrieve, set, and delete.'
  name: Cavuno Page content API
  slug: cavuno-com-page-content-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Candidate-access paywall configuration, offers, and subscription state.
  name: Cavuno Paywall API
  slug: cavuno-com-paywall-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Job-posting plans sold on your board: create, publish, price, and features.'
  name: Cavuno Plans API
  slug: cavuno-com-plans-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, update, and delete board redirect rules.
  name: Cavuno Redirects API
  slug: cavuno-com-redirects-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Reference values accepted by the remote-permit and remote-timezone job fields.
  name: Cavuno Remote taxonomies API
  slug: cavuno-com-remote-taxonomies-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Contact-led employer pricing cards: create, reorder, publish, hide, and archive.'
  name: Cavuno Sales-led plans API
  slug: cavuno-com-sales-led-plans-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Read and update your board settings.
  name: Cavuno Settings API
  slug: cavuno-com-settings-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Create, list, update, and delete job skills, and manage their aliases.
  name: Cavuno Skills API
  slug: cavuno-com-skills-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Job-alert subscribers: list, export, un/resubscribe, and import.'
  name: Cavuno Subscribers API
  slug: cavuno-com-subscribers-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: 'Unified billing ledger: job-posting orders and employer-subscription transactions.'
  name: Cavuno Transactions API
  slug: cavuno-com-transactions-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Your account's actionable product capacity (used, limit, remaining).
  name: Cavuno Usage API
  slug: cavuno-com-usage-api
- baseURL: https://api.cavuno.com/v1
  baseurl_source: declared
  description: Configure Board-owned outbound webhook endpoints, inspect delivery history, and replay completed deliveries.
  name: Cavuno Webhooks API
  slug: cavuno-com-webhooks-api
artifact_total: 127
asyncapis:
- description: ''
  name: Cavuno Com Webhooks
  slug: cavuno-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cavuno-com/capabilities/cavuno-com-capability-edges.yml
  title: Cavuno Business Capability Map
  type: CapabilityMap
  url: capabilities/cavuno-com-capability-edges.yml
- group: start
  title: ''
  type: SignUp
  url: https://cavuno.com/auth/sign-up
- group: agent
  href: https://artifacts.apis.io/cavuno-com/agentic-access/cavuno-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cavuno-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cavuno-com/plans/cavuno-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cavuno-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cavuno-com/rules/cavuno-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cavuno-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cavuno-com/json-ld/cavuno-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cavuno-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cavuno-com/vocabulary/cavuno-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cavuno-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cavuno-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cavuno-com/asyncapi/cavuno-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cavuno-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cavuno-com/data-model/cavuno-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cavuno-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cavuno-com/changelog/cavuno-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cavuno-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/cavuno-com/conventions/cavuno-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cavuno-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cavuno.com/security
- group: auth
  href: https://artifacts.apis.io/cavuno-com/authentication/cavuno-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cavuno-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cavuno-com/lifecycle/cavuno-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cavuno-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cavuno-com/errors/cavuno-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cavuno-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cavuno-com/conformance/cavuno-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cavuno-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cavuno-com/llms/cavuno-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cavuno-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cavuno-com/well-known/cavuno-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cavuno-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cavuno-com/hosts/cavuno-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cavuno-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cavuno-com/vendors/cavuno-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cavuno-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cavuno.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://cavuno.com/security
- group: build
  title: ''
  type: SDKs
  url: https://cavuno.com/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cavuno.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wollemiahq
- group: operate
  title: ''
  type: ChangeLog
  url: https://cavuno.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://cavuno.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://cavuno.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/cavuno-com/security/cavuno-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cavuno-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cavuno-com/security/cavuno-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cavuno-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cavuno-com/security/cavuno-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cavuno-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cavuno.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cavuno.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cavuno.com/docs#getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://cavuno.com/pricing
- group: commercial
  href: https://artifacts.apis.io/cavuno-com/terms/cavuno-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cavuno-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cavuno-com/privacy/cavuno-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cavuno-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cavuno-com/eligibility/cavuno-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cavuno-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cavuno-com/ai-preferences/cavuno-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cavuno-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cavuno-com/data-license/cavuno-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cavuno-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cavuno.com/.well-known/skills/index.json
created: '2026-11-04'
description: Create an AI‑powered job board for your association, publication, community, or business. Cavuno lets you customize the board, automatically add relevant jobs, and grow your platform with ease. It offers a flexible, modern solution for managing job listings and engaging audiences.
finops:
- has_sources: true
  method: derived
  name: Cavuno Finops
  primary_unit: seat
  service_category: ''
  slug: cavuno-com-finops
  template: false
image: https://cavuno.com/api/marketing/og/dashboard?page=home&v=3
json_schemas:
- name: AgentFeedbackAccepted
  property_count: 3
  slug: cavuno-com-agent-feedback-accepted
- name: AgentFeedbackReport
  property_count: 16
  slug: cavuno-com-agent-feedback-report
- name: AuditLogEntryDetail
  property_count: 13
  slug: cavuno-com-audit-log-entry-detail
- name: AuditLogEntry
  property_count: 10
  slug: cavuno-com-audit-log-entry
- name: BackfillRule
  property_count: 9
  slug: cavuno-com-backfill-rule
- name: BackfillSettings
  property_count: 7
  slug: cavuno-com-backfill-settings
- name: BackfillStatus
  property_count: 15
  slug: cavuno-com-backfill-status
- name: BillingBuilderCredits
  property_count: 4
  slug: cavuno-com-billing-builder-credits
- name: BillingCheckout
  property_count: 5
  slug: cavuno-com-billing-checkout
- name: BillingConnect
  property_count: 9
  slug: cavuno-com-billing-connect
- name: BillingSubscription
  property_count: 7
  slug: cavuno-com-billing-subscription
- name: BillingTax
  property_count: 9
  slug: cavuno-com-billing-tax
- name: BillingUpgrade
  property_count: 5
  slug: cavuno-com-billing-upgrade
- name: BlogAuthor
  property_count: 18
  slug: cavuno-com-blog-author
- name: BlogPostSummary
  property_count: 22
  slug: cavuno-com-blog-post-summary
- name: BlogPostsBatchRequest
  property_count: 1
  slug: cavuno-com-blog-posts-batch-request
- name: BlogTag
  property_count: 10
  slug: cavuno-com-blog-tag
- name: CandidateProfileProjection
  property_count: 8
  slug: cavuno-com-candidate-profile-projection
- name: Candidate
  property_count: 12
  slug: cavuno-com-candidate
- name: CandidateSyncSnapshot
  property_count: 11
  slug: cavuno-com-candidate-sync-snapshot
- name: Category
  property_count: 9
  slug: cavuno-com-category
- name: CompanyPlanInvoice
  property_count: 16
  slug: cavuno-com-company-plan-invoice
- name: CompanyRoutingRulePreview
  property_count: 6
  slug: cavuno-com-company-routing-rule-preview
- name: CompanySummary
  property_count: 17
  slug: cavuno-com-company-summary
- name: Coupon
  property_count: 12
  slug: cavuno-com-coupon
- name: CreateAuthorBody
  property_count: 14
  slug: cavuno-com-create-author-body
- name: CreateBackfillRuleBody
  property_count: 5
  slug: cavuno-com-create-backfill-rule-body
- name: CreateBlogPostBody
  property_count: 17
  slug: cavuno-com-create-blog-post-body
- name: CreateCategoryBody
  property_count: 5
  slug: cavuno-com-create-category-body
- name: CreateCouponBody
  property_count: 9
  slug: cavuno-com-create-coupon-body
- name: CreateDistributionFeedBody
  property_count: 6
  slug: cavuno-com-create-distribution-feed-body
- name: CreateEmailDomainBody
  property_count: 3
  slug: cavuno-com-create-email-domain-body
- name: CreateJobBody
  property_count: 34
  slug: cavuno-com-create-job-body
- name: CreatePromotionCodeBody
  property_count: 6
  slug: cavuno-com-create-promotion-code-body
- name: CreateTagBody
  property_count: 6
  slug: cavuno-com-create-tag-body
- name: DevelopmentOrigin
  property_count: 5
  slug: cavuno-com-development-origin
- name: DistributionFeedOrigin
  property_count: 5
  slug: cavuno-com-distribution-feed-origin
- name: DistributionFeed
  property_count: 18
  slug: cavuno-com-distribution-feed
- name: DistributionSettings
  property_count: 2
  slug: cavuno-com-distribution-settings
- name: DomainProbe
  property_count: 8
  slug: cavuno-com-domain-probe
- name: Domain
  property_count: 14
  slug: cavuno-com-domain
- name: EmailDomain
  property_count: 12
  slug: cavuno-com-email-domain
- name: ExportRow
  property_count: 1
  slug: cavuno-com-export-row
- name: Job
  property_count: 45
  slug: cavuno-com-job
- name: JobSummary
  property_count: 28
  slug: cavuno-com-job-summary
- name: MergeTaxonomyBody
  property_count: 1
  slug: cavuno-com-merge-taxonomy-body
- name: OperationResource
  property_count: 12
  slug: cavuno-com-operation-resource
- name: OperatorApplicationDetail
  property_count: 20
  slug: cavuno-com-operator-application-detail
- name: PatchSettingsBody
  property_count: 66
  slug: cavuno-com-patch-settings-body
- name: PromotionCode
  property_count: 9
  slug: cavuno-com-promotion-code
- name: ReconcileCandidateBody
  property_count: 7
  slug: cavuno-com-reconcile-candidate-body
- name: RenameCouponBody
  property_count: 1
  slug: cavuno-com-rename-coupon-body
- name: SearchCompaniesBody
  property_count: 4
  slug: cavuno-com-search-companies-body
- name: SearchConsoleComparisonResponse
  property_count: 9
  slug: cavuno-com-search-console-comparison-response
- name: TaxonomyMergePreview
  property_count: 8
  slug: cavuno-com-taxonomy-merge-preview
- name: TaxonomyMerge
  property_count: 7
  slug: cavuno-com-taxonomy-merge
- name: UpdateAuthorBody
  property_count: 14
  slug: cavuno-com-update-author-body
- name: UpdateBackfillRuleBody
  property_count: 5
  slug: cavuno-com-update-backfill-rule-body
- name: UpdateBackfillSettingsBody
  property_count: 5
  slug: cavuno-com-update-backfill-settings-body
- name: UpdateBlogPostBody
  property_count: 17
  slug: cavuno-com-update-blog-post-body
- name: UpdateCategoryBody
  property_count: 4
  slug: cavuno-com-update-category-body
- name: UpdateCompanyBody
  property_count: 11
  slug: cavuno-com-update-company-body
- name: UpdateDistributionFeedBody
  property_count: 6
  slug: cavuno-com-update-distribution-feed-body
- name: UpdateDistributionSettingsBody
  property_count: 1
  slug: cavuno-com-update-distribution-settings-body
- name: UpdateJobBody
  property_count: 31
  slug: cavuno-com-update-job-body
- name: UpdateTagBody
  property_count: 6
  slug: cavuno-com-update-tag-body
jsonld:
- class_count: 120
  name: Cavuno Com Context
  property_count: 283
  slug: cavuno-com-context
layout: provider
modified: '2026-11-04'
name: Cavuno
nav: Providers
network: true
overview: 'Cavuno publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Agent feedback API, Analytics API, Audit logs API, and 38 more. Tagged areas include Job Board Software, Artificial Intelligence, Community Platforms, and Monetization.


  The Cavuno catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cavuno''s developer surface includes signup flow, changelog, authentication, engineering blog, API reference, documentation, getting-started guide, and 35 more developer resources.'
plans:
- name: Cavuno Plans Pricing
  plan_count: 6
  slug: cavuno-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Cavuno Rate Limits
  slug: cavuno-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Cavuno API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 14
  slug: cavuno-com-rules
scopes:
- name: Cavuno Scopes
  scope_count: 32
  slug: cavuno-com-scopes
  summary_line: 32 scopes
score:
  band: exemplar
  composite: 81.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: 7.07
      facet: upsert
      mean: 7.06
      score: 77.8
      weight: 0.1
    base: 70.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.36
  coverage:
    artifact_dirs: 45
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 35.6
    contract_quality: 75.5
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 81.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 77.8
security:
- kind: authentication
  name: Cavuno Authentication
  slug: cavuno-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cavuno Domain Security
  slug: cavuno-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cavuno Vulnerability Disclosure
  slug: cavuno-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cavuno Trust Center
  slug: cavuno-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 8
skills:
- name: cavuno-com-bulk-job-changes
  slug: cavuno-com-bulk-job-changes
  url: https://artifacts.apis.io/cavuno-com/skills/cavuno-com-bulk-job-changes.md
- name: cavuno-com-create-and-test-webhook-endpoint
  slug: cavuno-com-create-and-test-webhook-endpoint
  url: https://artifacts.apis.io/cavuno-com/skills/cavuno-com-create-and-test-webhook-endpoint.md
- name: cavuno-com-create-company
  slug: cavuno-com-create-company
  url: https://artifacts.apis.io/cavuno-com/skills/cavuno-com-create-company.md
- name: cavuno-com-manage-employer-membership-invites
  slug: cavuno-com-manage-employer-membership-invites
  url: https://artifacts.apis.io/cavuno-com/skills/cavuno-com-manage-employer-membership-invites.md
- name: cavuno-com-post-a-job
  slug: cavuno-com-post-a-job
  url: https://artifacts.apis.io/cavuno-com/skills/cavuno-com-post-a-job.md
- name: cavuno-com-publish-blog-post
  slug: cavuno-com-publish-blog-post
  url: https://artifacts.apis.io/cavuno-com/skills/cavuno-com-publish-blog-post.md
- name: cavuno-com-refund-transaction
  slug: cavuno-com-refund-transaction
  url: https://artifacts.apis.io/cavuno-com/skills/cavuno-com-refund-transaction.md
- name: cavuno-com-webhook-endpoint-setup
  slug: cavuno-com-webhook-endpoint-setup
  url: https://artifacts.apis.io/cavuno-com/skills/cavuno-com-webhook-endpoint-setup.md
slug: cavuno-com
tags:
- Job Board Software
- Artificial Intelligence
- Community Platforms
- Monetization
website: https://cavuno.com/
---
