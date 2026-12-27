---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Comma Agentic Access
  operation_count: 53
  slug: commareports-com-agentic-access
  summary_line: 53 operations · 30 acting
api_count: 1
apis:
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Usage and plan limits for the token's owner.
  name: Comma Account API
  slug: commareports-com-account-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: 'Files attached to a report (images, stylesheets, data). Limits: 25 MB per file, 250 MB and 500 files per report.'
  name: Comma Assets API
  slug: commareports-com-assets-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Threaded, optionally text-anchored comments and replies.
  name: Comma Comments API
  slug: commareports-com-comments-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Encrypted third-party credentials (PostHog, Databricks, Supabase, Google Drive, Stripe, Slack) that skills can read data through.
  name: Comma Connectors API
  slug: commareports-com-connectors-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Machine-readable API metadata.
  name: Comma Meta API
  slug: commareports-com-meta-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Webhook subscriptions on report events, deliverable as Slack, Discord, or plain JSON payloads.
  name: Comma Notifications API
  slug: commareports-com-notifications-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Create, read, search, and update HTML reports.
  name: Comma Reports API
  slug: commareports-com-reports-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Standing AI reviewer agents that re-check a report when it changes and post findings as comments.
  name: Comma Reviewers API
  slug: commareports-com-reviewers-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Claude Code review sessions and manual reviewer runs.
  name: Comma Reviews API
  slug: commareports-com-reviews-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Revision history and line-level diffs. Every HTML update appends a revision; the share URL stays stable.
  name: Comma Revisions API
  slug: commareports-com-revisions-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: 'Scheduled regeneration: a routine fires a webhook or runs a skill on a cron and appends the output as a new revision.'
  name: Comma Routines API
  slug: commareports-com-routines-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Visibility and link permissions for the public share view (/p/:id).
  name: Comma Sharing API
  slug: commareports-com-sharing-api
- baseURL: https://commareports.com/api/v1
  baseurl_source: declared
  description: Reusable prompts (inline, uploaded .zip bundle, or pinned GitHub SKILL.md) that routines execute.
  name: Comma Skills API
  slug: commareports-com-skills-api
artifact_total: 62
common:
- group: agent
  href: https://artifacts.apis.io/commareports-com/agentic-access/commareports-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commareports-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/commareports-com/rate-limits/commareports-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commareports-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commareports-com/plans/commareports-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commareports-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commareports-com/rules/commareports-com-rules.yml
  title: ''
  type: Spectral
  url: rules/commareports-com-rules.yml
- group: design
  href: https://artifacts.apis.io/commareports-com/json-ld/commareports-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commareports-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/commareports-com/vocabulary/commareports-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commareports-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/commareports-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/commareports-com/data-model/commareports-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commareports-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/commareports-com/cli/commareports-com-cli.yml
  title: ''
  type: CLI
  url: cli/commareports-com-cli.yml
- group: design
  href: https://artifacts.apis.io/commareports-com/conventions/commareports-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commareports-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commareports-com/scopes/commareports-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/commareports-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/commareports-com/lifecycle/commareports-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commareports-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commareports-com/errors/commareports-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/commareports-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/commareports-com/errors/commareports-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/commareports-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/commareports-com/conformance/commareports-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commareports-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/commareports-com/overlays/commareports-com-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commareports-com-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/commareports-com/llms/commareports-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commareports-com-llms.txt
- group: build
  href: https://artifacts.apis.io/commareports-com/mcp/commareports-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/commareports-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/commareports-com/mcp/commareports-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commareports-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/commareports-com/hosts/commareports-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commareports-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/commareports-com/integrations/commareports-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commareports-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commareports-com/vendors/commareports-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commareports-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/commareports-com/packages/commareports-com-packages.yml
  title: ''
  type: SDKs
  url: packages/commareports-com-packages.yml
- group: build
  href: https://artifacts.apis.io/commareports-com/packages/commareports-com-packages.yml
  title: ''
  type: Packages
  url: packages/commareports-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/commareports-com/authentication/commareports-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commareports-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://commareports.com/
- group: docs
  title: ''
  type: Documentation
  url: https://commareports.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://commareports.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://commareports.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://commareports.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://commareports.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://commareports.com/login?intent=signup&next=%2Fdashboard
- group: start
  title: ''
  type: Login
  url: https://commareports.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commareports.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commareports.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://commareports.com/security
- group: operate
  title: ''
  type: Support
  url: https://commareports.com/contact
- group: company
  title: ''
  type: About
  url: https://commareports.com/about
- group: other
  title: ''
  type: RSSFeed
  url: https://commareports.com/feed.xml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/doramirdor/comma-plugin
- group: auth
  href: https://artifacts.apis.io/commareports-com/security/commareports-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commareports-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/commareports-com/security/commareports-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commareports-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/commareports-com/terms/commareports-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commareports-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commareports-com/privacy/commareports-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commareports-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commareports-com/eligibility/commareports-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commareports-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commareports-com/ai-preferences/commareports-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commareports-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/commareports-com/data-license/commareports-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commareports-com-data-license.yml
created: '2026-11-04'
description: 'Comma (commareports.com), built by Nadir Tech LLC, turns any HTML report into a collaborative workspace: paste HTML, upload a file, or publish from CI or an AI agent to get a permanent link that renders the report untouched in a sandbox, with Google-Docs-style comments anchored to the exact paragraph, chart or table cell, versioning on the same URL, sharing controls, scheduled refreshes, a REST API, and an MCP server / Claude Code plugin so agents can publish reports and read comments back.'
image: https://commareports.com/og.png
json_schemas:
- name: Asset
  property_count: 6
  slug: commareports-com-asset
- name: AssetUploadRequest
  property_count: 3
  slug: commareports-com-asset-upload-request
- name: CommentCreateRequest
  property_count: 5
  slug: commareports-com-comment-create-request
- name: CommentCreated
  property_count: 4
  slug: commareports-com-comment-created
- name: CommentsPage
  property_count: 2
  slug: commareports-com-comments-page
- name: ConnectorCreateRequest
  property_count: 4
  slug: commareports-com-connector-create-request
- name: ConnectorPatchRequest
  property_count: 3
  slug: commareports-com-connector-patch-request
- name: Connector
  property_count: 9
  slug: commareports-com-connector
- name: Diff
  property_count: 5
  slug: commareports-com-diff
- name: NotificationCreateRequest
  property_count: 6
  slug: commareports-com-notification-create-request
- name: NotificationPatchRequest
  property_count: 7
  slug: commareports-com-notification-patch-request
- name: NotificationSubscription
  property_count: 11
  slug: commareports-com-notification-subscription
- name: NotificationTestResult
  property_count: 3
  slug: commareports-com-notification-test-result
- name: PlanCaps
  property_count: 11
  slug: commareports-com-plan-caps
- name: Reply
  property_count: 5
  slug: commareports-com-reply
- name: ReportCreateRequest
  property_count: 10
  slug: commareports-com-report-create-request
- name: Report
  property_count: 15
  slug: commareports-com-report
- name: ReviewRun
  property_count: 4
  slug: commareports-com-review-run
- name: ReviewSessionCreated
  property_count: 4
  slug: commareports-com-review-session-created
- name: ReviewSession
  property_count: 6
  slug: commareports-com-review-session
- name: ReviewerCreateRequest
  property_count: 7
  slug: commareports-com-reviewer-create-request
- name: ReviewerPatchRequest
  property_count: 6
  slug: commareports-com-reviewer-patch-request
- name: Reviewer
  property_count: 12
  slug: commareports-com-reviewer
- name: Revision
  property_count: 8
  slug: commareports-com-revision
- name: RevisionWithHtml
  property_count: 10
  slug: commareports-com-revision-with-html
- name: RoutineCreateRequest
  property_count: 9
  slug: commareports-com-routine-create-request
- name: Routine
  property_count: 15
  slug: commareports-com-routine
- name: SharePutRequest
  property_count: 5
  slug: commareports-com-share-put-request
- name: ShareSettings
  property_count: 12
  slug: commareports-com-share-settings
- name: SkillCreateGithub
  property_count: 4
  slug: commareports-com-skill-create-github
- name: SkillCreateInline
  property_count: 7
  slug: commareports-com-skill-create-inline
- name: SkillPatchRequest
  property_count: 7
  slug: commareports-com-skill-patch-request
- name: Skill
  property_count: 10
  slug: commareports-com-skill
- name: Usage
  property_count: 10
  slug: commareports-com-usage
jsonld:
- class_count: 49
  name: Commareports Com Context
  property_count: 126
  slug: commareports-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at commareports.com over streamable HTTP requiring an API key; 42 tools listed.
  name: Comma MCP server
  slug: comma
modified: '2026-11-04'
name: Comma
nav: Providers
network: true
overview: 'Comma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Assets API, Comments API, and 10 more. Tagged areas include Company, Reports, Collaboration, Comments, and HTML.


  The Comma catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Comma''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Comma Plans Pricing
  plan_count: 2
  slug: commareports-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Comma Rate Limits
  slug: commareports-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Comma API Rules
  rule_count: 63
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 10
  slug: commareports-com-rules
scopes:
- name: Comma Scopes
  scope_count: 7
  slug: commareports-com-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.31
  coverage:
    artifact_dirs: 36
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 77.2
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Comma Authentication
  slug: commareports-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Comma Domain Security
  slug: commareports-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Comma Vulnerability Disclosure
  slug: commareports-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: compare-revisions
  slug: commareports-com-compare-revisions
  url: https://artifacts.apis.io/commareports-com/skills/commareports-com-compare-revisions.md
- name: publish-and-iterate-on-comments
  slug: commareports-com-publish-and-iterate-on-comments
  url: https://artifacts.apis.io/commareports-com/skills/commareports-com-publish-and-iterate-on-comments.md
- name: run-ai-reviewers
  slug: commareports-com-run-ai-reviewers
  url: https://artifacts.apis.io/commareports-com/skills/commareports-com-run-ai-reviewers.md
- name: schedule-a-refreshing-report
  slug: commareports-com-schedule-a-refreshing-report
  url: https://artifacts.apis.io/commareports-com/skills/commareports-com-schedule-a-refreshing-report.md
- name: share-a-report
  slug: commareports-com-share-a-report
  url: https://artifacts.apis.io/commareports-com/skills/commareports-com-share-a-report.md
slug: commareports-com
tags:
- Company
- Reports
- Collaboration
- Comments
- HTML
- MCP
- AI Agents
- Data Visualization
website: https://commareports.com/
---
