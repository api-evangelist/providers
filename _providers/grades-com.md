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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 229
  human_in_the_loop: 6
  name: Grades.com Agentic Access
  operation_count: 437
  slug: grades-com-agentic-access
  summary_line: 437 operations · 229 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: 'The signed-in user or the key''s owner: who you are and which businesses you can reach.'
  name: Grades.com Account API
  slug: grades-com-account-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: 'Agency accounts: client businesses, members and the agency plan.'
  name: Grades.com Agencies API
  slug: grades-com-agencies-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Alerts about new and low-rated reviews (Premium).
  name: Grades.com Alerts API
  slug: grades-com-alerts-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Your businesses (companies, by uuid), their locations, settings and permissions. Scopes `companies:read` / `companies:write`.
  name: Grades.com Businesses and locations API
  slug: grades-com-businesses-and-locations-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Your competitors and how you compare.
  name: Grades.com Competitor Map API
  slug: grades-com-competitor-map-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: 'The public directory at reviews.grades.com: profiles, search, rankings, and your own listing. Scope `directory:read`.'
  name: Grades.com Directory API
  slug: grades-com-directory-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Bug reports and feature requests you sent us.
  name: Grades.com Feedback API
  slug: grades-com-feedback-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: 'Grades.com AI: the reply and report queue (drafts, approvals), its rules and settings, connected review-site accounts, and questions to Grades.com AI.'
  name: Grades.com AI API
  slug: grades-com-grades-com-ai-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: 'Bring your review history and customer list over from another platform (an export file from Birdeye, Podium or any CSV / Excel file): upload, check the mapping, start, and undo if needed.'
  name: Grades.com Imports API
  slug: grades-com-imports-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Job-done connectors, integration keys, CSV / Google Sheets / BigQuery exports, Slack and Google Chat hooks and Ask from your invoices (the email-trigger address).
  name: Grades.com Integrations and exports API
  slug: grades-com-integrations-and-exports-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: The location's plan, trial and plan changes.
  name: Grades.com Plan and billing API
  slug: grades-com-plan-and-billing-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: 'Reviews and the rating summary for your website, with a publishable key (`gk_pub_...`): only reviews you have not hidden, never Yelp text, cacheable, CORS open.'
  name: Grades.com Public reviews API
  slug: grades-com-public-reviews-api-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Flat tables for reporting and BI tools (Looker Studio, Power BI, Excel). Scope `reviews:read`.
  name: Grades.com Reports API
  slug: grades-com-reports-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: 'Customer cases: unhappy reviewers you follow up with (never contacts the review site), and the business''s own dispute decisions: answer a dispute''s question, pick the site''s ground, leave a review up,'
  name: Grades.com Review Disputes API
  slug: grades-com-review-disputes-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Review pages about you found on the web and what AI assistants say about you (AI Reputation).
  name: Grades.com Review Monitoring API
  slug: grades-com-review-monitoring-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Your review page (the link you send customers) and Reviews on Grades.com.
  name: Grades.com Review pages API
  slug: grades-com-review-pages-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: 'Contacts, review requests and campaigns. Same message for every customer (no review gating, 16 CFR 465). Text messages: on plans that include them, only to customers with a recorded consent, 9 AM-8 PM'
  name: Grades.com Review requests API
  slug: grades-com-review-requests-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: The review sites connected to a business, source discovery and the review-site catalog.
  name: Grades.com Review sources API
  slug: grades-com-review-sources-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Saved widgets, the Review Showcase, the AI widget summary and the RSS / Atom / JSON review feeds.
  name: Grades.com Review widgets and feeds API
  slug: grades-com-review-widgets-and-feeds-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: 'Reviews from every connected site: list, search, history, stats, strengths, tags, flags, replies, AI reply drafts and hiding. Scopes `reviews:read` / `reviews:write`. Yelp review text only with record'
  name: Grades.com Reviews API
  slug: grades-com-reviews-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Ready-to-share posts made from a review, a milestone, an award or a grade.
  name: Grades.com Social Posts API
  slug: grades-com-social-posts-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: Members of a business and their roles.
  name: Grades.com Team API
  slug: grades-com-team-api
- baseURL: https://app.grades.com/api/v1
  baseurl_source: declared
  description: HTTPS endpoints that receive signed events (review.created, review.replied...). Scope `reviews:write`.
  name: Grades.com Webhooks API
  slug: grades-com-webhooks-api
- description: Hosted Model Context Protocol server over Streamable HTTP with OAuth 2.1 sign-in (or a Grades.com API key) that lets Claude, ChatGPT, Cursor and other AI clients read a business's reviews, draft and p
  name: Grades.com Reviews MCP
  slug: reviews-mcp
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Hidden beta, enabled per business by Grades.com: sites that copy a business''s name. Not part of the public reference.'
  name: Grades.com Impersonation Watch API
  slug: grades-com-impersonation-watch-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Achievements: count milestones of a business (session).'
  name: Grades.com Achievements API
  slug: grades-com-achievements-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: AI agent for the dashboard (session); same payloads as API v1.
  name: Grades.com Agent API
  slug: grades-com-agent-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: AIReply
  name: Grades.com AI Reply API
  slug: grades-com-aireply-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Secret API keys of the signed-in user.
  name: Grades.com API Key API
  slug: grades-com-api-key-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: The dashboard assistant (session).
  name: Grades.com Assistant API
  slug: grades-com-assistant-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Plans, trials and Stripe billing of a location (dashboard session).
  name: Grades.com Billing API
  slug: grades-com-billing-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Grades.com's own browser worker only. Not available to customer keys.
  name: Grades.com Browser worker API
  slug: grades-com-browser-worker-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Connected review-site accounts (review agent v2); same payloads as API v1.
  name: Grades.com Browser Sessions API
  slug: grades-com-browsersessions-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Apps and API keys connected to a business (session, owners and admins).
  name: Grades.com Business connected apps API
  slug: grades-com-business-connected-apps-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Webhooks of a business: test event, delivery log (session, owners and admins).'
  name: Grades.com Business webhooks API
  slug: grades-com-business-webhooks-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Celebration posts: ready-to-share social posts of milestones, awards and grades.'
  name: Grades.com Celebration posts API
  slug: grades-com-celebration-posts-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Dashboard session: the user''s businesses, their details, logo and AI settings.'
  name: Grades.com Company API
  slug: grades-com-company-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Company Users
  name: Grades.com Company Users API
  slug: grades-com-company-users-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Connections and the Needs attention banner (session).
  name: Grades.com Connections API
  slug: grades-com-connections-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Source discovery for the dashboard (session); same payloads as API v1.
  name: Grades.com Discovery API
  slug: grades-com-discovery-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: The Grades.com browser extension that files approved Review Disputes reports in the owner's own browser.
  name: Grades.com Dispute extension API
  slug: grades-com-dispute-extension-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: SmartSites Client Hub service keys only. Not available to customer keys.
  name: Grades.com Hub API
  slug: grades-com-hub-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: HubLinkRequests
  name: Grades.com Hub Link Requests API
  slug: grades-com-hublinkrequests-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Review Insights for the dashboard (session); same payload as API v1.
  name: Grades.com Insights API
  slug: grades-com-insights-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: The dashboard menu (session).
  name: Grades.com Menu API
  slug: grades-com-menu-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Dashboard session: the signed-in user''s notifications and their settings.'
  name: Grades.com Notification API
  slug: grades-com-notification-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Grades.com staff only (platform super admins). Not available to customer keys.
  name: Grades.com Platform admin API
  slug: grades-com-platform-admin-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Publishable keys for the public reviews API.
  name: Grades.com Publishable Key API
  slug: grades-com-publishablekey-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Review radar for the dashboard (session); same payloads as API v1.
  name: Grades.com Radar API
  slug: grades-com-radar-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: The referral program of a business (session, owners and admins).
  name: Grades.com Referrals API
  slug: grades-com-referrals-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Reply drafts saved by team members (session).
  name: Grades.com Reply Drafts API
  slug: grades-com-replydrafts-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Dashboard session: a business''s reviews, their history, export and statistics.'
  name: Grades.com Review API
  slug: grades-com-review-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Review pages for the dashboard (session); same payloads as API v1.
  name: Grades.com Review Pages API
  slug: grades-com-reviewpages-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: ReviewReply
  name: Grades.com Review Reply API
  slug: grades-com-reviewreply-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Dashboard session: the review sites connected to a business.'
  name: Grades.com Reviews Source API
  slug: grades-com-reviewssource-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Scheduled reports and their PDFs (dashboard session).
  name: Grades.com Scheduled Reports API
  slug: grades-com-scheduled-reports-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Review Showcase for the dashboard (session); same payloads as API v1.
  name: Grades.com Showcase API
  slug: grades-com-showcase-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Dashboard session: sign-in, sign-up, password reset, sign-out and the signed-in user''s profile.'
  name: Grades.com User API
  slug: grades-com-user-api
artifact_total: 180
asyncapis:
- description: ''
  name: Grades Com Webhooks
  slug: grades-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/grades-com/components/grades-com-components.yml
  title: ''
  type: Components
  url: components/grades-com-components.yml
- group: operate
  href: https://artifacts.apis.io/grades-com/changelog/grades-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/grades-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/grades-com/lifecycle/grades-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grades-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/grades-com/overlays/grades-com-reviews-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/grades-com-reviews-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/grades-com/integrations/grades-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/grades-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/grades-com/packages/grades-com-packages.yml
  title: ''
  type: SDKs
  url: packages/grades-com-packages.yml
- group: build
  href: https://artifacts.apis.io/grades-com/packages/grades-com-packages.yml
  title: ''
  type: Packages
  url: packages/grades-com-packages.yml
- group: other
  href: https://artifacts.apis.io/grades-com/capabilities/grades-com-capability-edges.yml
  title: Grades.com Business Capability Map
  type: X-CapabilityMap
  url: capabilities/grades-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/grades-com/agentic-access/grades-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grades-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/grades-com/rate-limits/grades-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grades-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grades-com/plans/grades-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grades-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grades-com/rules/grades-com-rules.yml
  title: ''
  type: Spectral
  url: rules/grades-com-rules.yml
- group: design
  href: https://artifacts.apis.io/grades-com/json-ld/grades-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grades-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/grades-com/vocabulary/grades-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grades-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grades-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grades-com/asyncapi/grades-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/grades-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/grades-com/data-model/grades-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grades-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/grades-com/conventions/grades-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/grades-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/grades-com/conventions/grades-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/grades-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/grades-com/authentication/grades-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grades-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/grades-com/errors/grades-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grades-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grades-com/conformance/grades-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grades-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grades-com/llms/grades-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grades-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/grades-com/well-known/grades-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grades-com-security.txt
- group: auth
  href: https://artifacts.apis.io/grades-com/well-known/grades-com-reviews-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grades-com-reviews-security.txt
- group: auth
  href: https://artifacts.apis.io/grades-com/well-known/grades-com-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grades-com-my-security.txt
- group: auth
  href: https://artifacts.apis.io/grades-com/well-known/grades-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grades-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/grades-com/well-known/grades-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grades-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/grades-com/well-known/grades-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grades-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/grades-com/hosts/grades-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/grades-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grades.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.grades.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.grades.com/
- group: auth
  title: ''
  type: Security
  url: https://www.grades.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grades.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.grades.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.grades.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.grades.com/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://www.grades.com/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.grades.com/developers/reference
- group: auth
  href: https://artifacts.apis.io/grades-com/scopes/grades-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/grades-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/grades-com/security/grades-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grades-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grades-com/security/grades-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grades-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grades.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.grades.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.grades.com/developers
- group: start
  title: ''
  type: SignUp
  url: https://www.grades.com/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smart-sites
- group: build
  title: ''
  type: Postman
  url: https://raw.githubusercontent.com/smart-sites/grades-api/main/postman/grades-reviews-api.postman_collection.json
- group: other
  title: ''
  type: APIsJSON
  url: https://raw.githubusercontent.com/smart-sites/grades-api/main/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://www.grades.com/.well-known/api-catalog
- group: build
  title: ''
  type: Integrations
  url: https://www.grades.com/integrations
- group: operate
  title: ''
  type: Contact
  url: https://www.grades.com/contact
- group: company
  title: ''
  type: About
  url: https://www.grades.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/grades-com/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@grades_com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/gradesdotcom
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.grades.com/developers/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.grades.com/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.grades.com/subprocessors
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.grades.com/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.grades.com/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.grades.com/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.grades.com/dpa
created: '2026-12-15'
description: Grades.com is a review management platform for businesses and agencies. Its Reviews API v1 and hosted Reviews MCP server read and search reviews from Google, Facebook, Trustpilot and other review sites, draft and post replies, send review requests by email or text, report ratings and AI Reputation results, and deliver signed webhooks when a review arrives or changes. Access uses scoped secret API keys, OAuth 2.1, or a publishable key for public review data.
image: https://www.grades.com/images/og/home.png
json_schemas:
- name: BillingChangePreview
  property_count: 21
  slug: grades-com-billing-change-preview
- name: BillingChangeRequest
  property_count: 6
  slug: grades-com-billing-change-request
- name: BillingQuote
  property_count: 12
  slug: grades-com-billing-quote
- name: Billing
  property_count: 61
  slug: grades-com-billing
- name: V1AgencyBilling
  property_count: 17
  slug: grades-com-v1-agency-billing
- name: V1AgencyClientInvitation
  property_count: 16
  slug: grades-com-v1-agency-client-invitation
- name: V1AgencyClient
  property_count: 10
  slug: grades-com-v1-agency-client
- name: V1Agency
  property_count: 13
  slug: grades-com-v1-agency
- name: V1AgentAction
  property_count: 36
  slug: grades-com-v1-agent-action
- name: V1AgentPolicyCheck
  property_count: 22
  slug: grades-com-v1-agent-policy-check
- name: V1AgentSettings
  property_count: 27
  slug: grades-com-v1-agent-settings
- name: V1AgentSettingsUpdate
  property_count: 27
  slug: grades-com-v1-agent-settings-update
- name: V1AiAnswer
  property_count: 22
  slug: grades-com-v1-ai-answer
- name: V1AiPerceptionMeta
  property_count: 4
  slug: grades-com-v1-ai-perception-meta
- name: V1AiPerception
  property_count: 8
  slug: grades-com-v1-ai-perception
- name: V1AiQuestion
  property_count: 12
  slug: grades-com-v1-ai-question
- name: V1AlertEvent
  property_count: 7
  slug: grades-com-v1-alert-event
- name: V1AlertSettings
  property_count: 4
  slug: grades-com-v1-alert-settings
- name: V1BigQueryExport
  property_count: 28
  slug: grades-com-v1-big-query-export
- name: V1BrowserConnectAttempt
  property_count: 9
  slug: grades-com-v1-browser-connect-attempt
- name: V1BrowserSession
  property_count: 16
  slug: grades-com-v1-browser-session
- name: V1CelebrationPublication
  property_count: 17
  slug: grades-com-v1-celebration-publication
- name: V1CelebrationSettings
  property_count: 6
  slug: grades-com-v1-celebration-settings
- name: V1ChatHook
  property_count: 20
  slug: grades-com-v1-chat-hook
- name: V1Company
  property_count: 24
  slug: grades-com-v1-company
- name: V1CompetitorAiAnswer
  property_count: 7
  slug: grades-com-v1-competitor-ai-answer
- name: V1CompetitorAiShareMeta
  property_count: 15
  slug: grades-com-v1-competitor-ai-share-meta
- name: V1CompetitorHeadToHead
  property_count: 7
  slug: grades-com-v1-competitor-head-to-head
- name: V1CompetitorMap
  property_count: 5
  slug: grades-com-v1-competitor-map
- name: V1CompetitorReportMeta
  property_count: 13
  slug: grades-com-v1-competitor-report-meta
- name: V1Competitor
  property_count: 22
  slug: grades-com-v1-competitor
- name: V1DataImportOne
  property_count: 2
  slug: grades-com-v1-data-import-one
- name: V1DataImportRow
  property_count: 3
  slug: grades-com-v1-data-import-row
- name: V1DataImport
  property_count: 22
  slug: grades-com-v1-data-import
- name: V1DirectReviewSettingsView
  property_count: 17
  slug: grades-com-v1-direct-review-settings-view
- name: V1DirectReviewState
  property_count: 15
  slug: grades-com-v1-direct-review-state
- name: V1DirectoryClaim
  property_count: 17
  slug: grades-com-v1-directory-claim
- name: V1DirectoryListing
  property_count: 21
  slug: grades-com-v1-directory-listing
- name: V1DirectoryRanking
  property_count: 14
  slug: grades-com-v1-directory-ranking
- name: V1DirectorySearchResult
  property_count: 19
  slug: grades-com-v1-directory-search-result
- name: V1DisputeOwnerDecision
  property_count: 11
  slug: grades-com-v1-dispute-owner-decision
- name: V1FeedbackRating
  property_count: 7
  slug: grades-com-v1-feedback-rating
- name: V1FeedbackReport
  property_count: 13
  slug: grades-com-v1-feedback-report
- name: V1FindRun
  property_count: 2
  slug: grades-com-v1-find-run
- name: V1ImportedReview
  property_count: 17
  slug: grades-com-v1-imported-review
- name: V1Integration
  property_count: 18
  slug: grades-com-v1-integration
- name: V1IntegrationSettingsInput
  property_count: 12
  slug: grades-com-v1-integration-settings-input
- name: V1IntegrationTest
  property_count: 5
  slug: grades-com-v1-integration-test
- name: V1Invoice
  property_count: 13
  slug: grades-com-v1-invoice
- name: V1InvoicesMeta
  property_count: 7
  slug: grades-com-v1-invoices-meta
- name: V1LocationStats
  property_count: 5
  slug: grades-com-v1-location-stats
- name: V1MenuBadges
  property_count: 9
  slug: grades-com-v1-menu-badges
- name: V1Notification
  property_count: 8
  slug: grades-com-v1-notification
- name: V1NotificationSettings
  property_count: 11
  slug: grades-com-v1-notification-settings
- name: V1PublicLocation
  property_count: 8
  slug: grades-com-v1-public-location
- name: V1PublicLocationsMeta
  property_count: 5
  slug: grades-com-v1-public-locations-meta
- name: V1PublicReview
  property_count: 13
  slug: grades-com-v1-public-review
- name: V1RecoveryCase
  property_count: 23
  slug: grades-com-v1-recovery-case
- name: V1RecoverySettings
  property_count: 12
  slug: grades-com-v1-recovery-settings
- name: V1Reply
  property_count: 14
  slug: grades-com-v1-reply
- name: V1ReportPageMeta
  property_count: 12
  slug: grades-com-v1-report-page-meta
- name: V1ReviewBadgePhotos
  property_count: 11
  slug: grades-com-v1-review-badge-photos
- name: V1ReviewFlag
  property_count: 21
  slug: grades-com-v1-review-flag
- name: V1ReviewInsights
  property_count: 14
  slug: grades-com-v1-review-insights
- name: V1ReviewMention
  property_count: 24
  slug: grades-com-v1-review-mention
- name: V1ReviewPageActivity
  property_count: 14
  slug: grades-com-v1-review-page-activity
- name: V1ReviewPage
  property_count: 47
  slug: grades-com-v1-review-page
- name: V1ReviewPageSettings
  property_count: 18
  slug: grades-com-v1-review-page-settings
- name: V1ReviewPageSuggestions
  property_count: 9
  slug: grades-com-v1-review-page-suggestions
- name: V1ReviewPostCandidate
  property_count: 14
  slug: grades-com-v1-review-post-candidate
- name: V1ReviewPostInput
  property_count: 12
  slug: grades-com-v1-review-post-input
- name: V1ReviewPostPreview
  property_count: 8
  slug: grades-com-v1-review-post-preview
- name: V1ReviewPostSet
  property_count: 12
  slug: grades-com-v1-review-post-set
- name: V1ReviewRequestAbTest
  property_count: 13
  slug: grades-com-v1-review-request-ab-test
- name: V1ReviewRequestCampaign
  property_count: 18
  slug: grades-com-v1-review-request-campaign
- name: V1ReviewRequestContact
  property_count: 26
  slug: grades-com-v1-review-request-contact
- name: V1ReviewRequest
  property_count: 22
  slug: grades-com-v1-review-request
- name: V1ReviewRequestSendOne
  property_count: 2
  slug: grades-com-v1-review-request-send-one
- name: V1ReviewRequestSettings
  property_count: 29
  slug: grades-com-v1-review-request-settings
- name: V1Review
  property_count: 47
  slug: grades-com-v1-review
- name: V1ReviewShowcase
  property_count: 12
  slug: grades-com-v1-review-showcase
- name: V1ReviewSite
  property_count: 10
  slug: grades-com-v1-review-site
- name: V1ReviewStrengths
  property_count: 6
  slug: grades-com-v1-review-strengths
- name: V1ReviewsVsAi
  property_count: 10
  slug: grades-com-v1-reviews-vs-ai
- name: V1ScheduledReportInput
  property_count: 16
  slug: grades-com-v1-scheduled-report-input
- name: V1ScheduledReportRun
  property_count: 9
  slug: grades-com-v1-scheduled-report-run
- name: V1ScheduledReport
  property_count: 27
  slug: grades-com-v1-scheduled-report
- name: V1ShopifyPrivacyReport
  property_count: 6
  slug: grades-com-v1-shopify-privacy-report
- name: V1ShowcaseInput
  property_count: 14
  slug: grades-com-v1-showcase-input
- name: V1ShowcaseMeta
  property_count: 14
  slug: grades-com-v1-showcase-meta
- name: V1SiteRequestCase
  property_count: 15
  slug: grades-com-v1-site-request-case
- name: V1SiteRequestResult
  property_count: 7
  slug: grades-com-v1-site-request-result
- name: V1SourceCandidate
  property_count: 15
  slug: grades-com-v1-source-candidate
- name: V1Source
  property_count: 17
  slug: grades-com-v1-source
- name: V1Stats
  property_count: 10
  slug: grades-com-v1-stats
- name: V1TeamMember
  property_count: 15
  slug: grades-com-v1-team-member
- name: V1WebhookDeliveryAttempt
  property_count: 17
  slug: grades-com-v1-webhook-delivery-attempt
- name: V1WebhookEndpointCreated
  property_count: 12
  slug: grades-com-v1-webhook-endpoint-created
- name: V1WebhookEndpoint
  property_count: 11
  slug: grades-com-v1-webhook-endpoint
- name: V1WebhookTestResult
  property_count: 10
  slug: grades-com-v1-webhook-test-result
- name: V1WidgetData
  property_count: 22
  slug: grades-com-v1-widget-data
- name: V1WidgetEmbed
  property_count: 12
  slug: grades-com-v1-widget-embed
- name: V1WidgetMeta
  property_count: 20
  slug: grades-com-v1-widget-meta
- name: V1WidgetSummaryState
  property_count: 7
  slug: grades-com-v1-widget-summary-state
jsonld:
- class_count: 120
  name: Grades Com Context
  property_count: 654
  slug: grades-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.grades.com over streamable HTTP requiring OAuth; 299 tools listed.
  name: 'Grades.com: Review Management'
  slug: com-grades-review-management
modified: '2026-12-24'
name: Grades.com
nav: Providers
network: true
overview: 'Grades.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Account API, Agencies API, Alerts API, and 55 more. Tagged areas include Company, Reviews, Reputation Management, Artificial Intelligence, and Software-as-a-Service.


  The Grades.com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Grades.com''s developer surface includes changelog, authentication, support, pricing, getting-started guide, API reference, documentation, and 57 more developer resources.'
plans:
- name: Grades.com Plans Pricing
  plan_count: 3
  slug: grades-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 8
  name: Grades.com Rate Limits
  slug: grades-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 122
  extends:
  - spectral:oas
  name: Grades.com API Rules
  rule_count: 81
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 19
  slug: grades-com-rules
scopes:
- name: Grades.com Scopes
  scope_count: 12
  slug: grades-com-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: exemplar
  composite: 82.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.45
      facet: regulatory
      mean: 15.1
      score: 58.1
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 66.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 82.6
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.6
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 72.6
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: Grades.com Authentication
  slug: grades-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Grades.com Domain Security
  slug: grades-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Grades.com Vulnerability Disclosure
  slug: grades-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: grades-com-change-billing-plan
  slug: grades-com-change-billing-plan
  url: https://artifacts.apis.io/grades-com/skills/grades-com-change-billing-plan.md
- name: grades-com-create-test-webhook
  slug: grades-com-create-test-webhook
  url: https://artifacts.apis.io/grades-com/skills/grades-com-create-test-webhook.md
- name: grades-com-export-reviews-csv
  slug: grades-com-export-reviews-csv
  url: https://artifacts.apis.io/grades-com/skills/grades-com-export-reviews-csv.md
- name: grades-com-list-locations-and-stats
  slug: grades-com-list-locations-and-stats
  url: https://artifacts.apis.io/grades-com/skills/grades-com-list-locations-and-stats.md
- name: grades-com-reply-to-review
  slug: grades-com-reply-to-review
  url: https://artifacts.apis.io/grades-com/skills/grades-com-reply-to-review.md
- name: review-management
  slug: grades-com-review-management
  url: https://artifacts.apis.io/grades-com/skills/grades-com-review-management.md
- name: grades-com-send-review-request
  slug: grades-com-send-review-request
  url: https://artifacts.apis.io/grades-com/skills/grades-com-send-review-request.md
slug: grades-com
tags:
- Company
- Reviews
- Reputation Management
- Artificial Intelligence
- Software-as-a-Service
- Marketing
- Webhook
- MCP
website: https://www.grades.com
---
