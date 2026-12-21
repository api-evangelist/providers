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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 374
  human_in_the_loop: 16
  name: Grades.com Agentic Access
  operation_count: 702
  slug: grades-com-agentic-access
  summary_line: 702 operations · 374 acting · 16 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'The signed-in user or the key''s owner: who you are and which businesses you can reach.'
  name: Grades.com Account API
  slug: grades-com-account-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Achievements: count milestones of a business (session).'
  name: Grades.com Achievements API
  slug: grades-com-achievements-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Agency accounts: client businesses, members and the agency plan.'
  name: Grades.com Agencies API
  slug: grades-com-agencies-api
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
  description: Alerts about new and low-rated reviews (Premium).
  name: Grades.com Alerts API
  slug: grades-com-alerts-api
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
  description: Your businesses (companies, by uuid), their locations, settings and permissions. Scopes `companies:read` / `companies:write`.
  name: Grades.com Businesses and locations API
  slug: grades-com-businesses-and-locations-api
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
  description: Your competitors and how you compare.
  name: Grades.com Competitor Map API
  slug: grades-com-competitor-map-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Connections and the Needs attention banner (session).
  name: Grades.com Connections API
  slug: grades-com-connections-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'The public directory at reviews.grades.com: profiles, search, rankings, and your own listing. Scope `directory:read`.'
  name: Grades.com Directory API
  slug: grades-com-directory-api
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
  description: Bug reports and feature requests you sent us.
  name: Grades.com Feedback API
  slug: grades-com-feedback-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Grades.com AI: the reply and report queue (drafts, approvals), its rules and settings, connected review-site accounts, and questions to Grades.com AI.'
  name: Grades.com Grades.com AI API
  slug: grades-com-grades-com-ai-api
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
  description: 'Hidden beta, enabled per business by Grades.com: sites that copy a business''s name. Not part of the public reference.'
  name: Grades.com Impersonation Watch API
  slug: grades-com-impersonation-watch-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Bring your review history and customer list over from another platform (an export file from Birdeye, Podium or any CSV / Excel file): upload, check the mapping, start, and undo if needed.'
  name: Grades.com Imports API
  slug: grades-com-imports-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Review Insights for the dashboard (session); same payload as API v1.
  name: Grades.com Insights API
  slug: grades-com-insights-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Job-done connectors, integration keys, CSV / Google Sheets / BigQuery exports, Slack and Google Chat hooks and Ask from your invoices (the email-trigger address).
  name: Grades.com Integrations and exports API
  slug: grades-com-integrations-and-exports-api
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
  description: The location's plan, trial and plan changes.
  name: Grades.com Plan and billing API
  slug: grades-com-plan-and-billing-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Grades.com staff only (platform super admins). Not available to customer keys.
  name: Grades.com Platform admin API
  slug: grades-com-platform-admin-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Reviews and the rating summary for your website, with a publishable key (`gk_pub_...`): only reviews you have not hidden, never Yelp text, cacheable, CORS open.'
  name: Grades.com Public reviews API
  slug: grades-com-public-reviews-api-api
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
  description: Flat tables for reporting and BI tools (Looker Studio, Power BI, Excel). Scope `reviews:read`.
  name: Grades.com Reports API
  slug: grades-com-reports-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Dashboard session: a business''s reviews, their history, export and statistics.'
  name: Grades.com Review API
  slug: grades-com-review-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Customer cases: unhappy reviewers you follow up with (never contacts the review site), and the business''s own dispute decisions: answer a dispute''s question, pick the site''s ground, leave a review up,'
  name: Grades.com Review Disputes API
  slug: grades-com-review-disputes-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Review pages about you found on the web and what AI assistants say about you (AI Reputation).
  name: Grades.com Review Monitoring API
  slug: grades-com-review-monitoring-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Your review page (the link you send customers) and Reviews on Grades.com.
  name: Grades.com Review pages API
  slug: grades-com-review-pages-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Contacts, review requests and campaigns. Same message for every customer (no review gating, 16 CFR 465). Text messages: on plans that include them, only to customers with a recorded consent, 9 AM-8 PM'
  name: Grades.com Review requests API
  slug: grades-com-review-requests-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: The review sites connected to a business, source discovery and the review-site catalog.
  name: Grades.com Review sources API
  slug: grades-com-review-sources-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Saved widgets, the Review Showcase, the AI widget summary and the RSS / Atom / JSON review feeds.
  name: Grades.com Review widgets and feeds API
  slug: grades-com-review-widgets-and-feeds-api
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
  description: 'Reviews from every connected site: list, search, history, stats, strengths, tags, flags, replies, AI reply drafts and hiding. Scopes `reviews:read` / `reviews:write`. Yelp review text only with record'
  name: Grades.com Reviews API
  slug: grades-com-reviews-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Dashboard session: the review sites connected to a business.'
  name: Grades.com Reviews Source API
  slug: grades-com-reviewssource-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Scheduled reports and their PDFs (dashboard session).
  name: Grades.com Scheduled reports API
  slug: grades-com-scheduled-reports-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Review Showcase for the dashboard (session); same payloads as API v1.
  name: Grades.com Showcase API
  slug: grades-com-showcase-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Ready-to-share posts made from a review, a milestone, an award or a grade.
  name: Grades.com Social Posts API
  slug: grades-com-social-posts-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Members of a business and their roles.
  name: Grades.com Team API
  slug: grades-com-team-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: 'Dashboard session: sign-in, sign-up, password reset, sign-out and the signed-in user''s profile.'
  name: Grades.com User API
  slug: grades-com-user-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: HTTPS endpoints that receive signed events (review.created, review.replied...). Scope `reviews:write`.
  name: Grades.com Webhooks API
  slug: grades-com-webhooks-api
- baseURL: https://app.grades.com/api
  baseurl_source: declared
  description: Secret API keys of the signed-in user.
  name: Grades.com API Key API
  slug: grades-com-api-key-api
artifact_total: 78
asyncapis:
- description: ''
  name: Grades Com Webhooks
  slug: grades-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/grades-com/capabilities/grades-com-capability-edges.yml
  title: Grades.com Business Capability Map
  type: CapabilityMap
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
  type: Hosts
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
created: '2026-12-15'
description: Grades.com provides an AI‑powered platform that helps businesses generate, manage, market, and analyze online reviews. The service offers tools for review collection, sentiment analysis, and publishing across multiple channels, aiming to improve brand reputation and customer engagement. With plans starting at $29 per month, it targets small to medium enterprises seeking automated review management solutions.
image: https://www.grades.com/images/og/home.png
json_schemas:
- name: Billing
  property_count: 59
  slug: grades-com-billing
- name: V1AgentAction
  property_count: 36
  slug: grades-com-v1-agent-action
- name: V1AiPerception
  property_count: 8
  slug: grades-com-v1-ai-perception
- name: V1ReviewInsights
  property_count: 14
  slug: grades-com-v1-review-insights
- name: V1ReviewPage
  property_count: 47
  slug: grades-com-v1-review-page
- name: V1Review
  property_count: 47
  slug: grades-com-v1-review
jsonld:
- class_count: 120
  name: Grades Com Context
  property_count: 667
  slug: grades-com-context
layout: provider
modified: '2026-12-15'
name: Grades.com
nav: Providers
network: true
overview: 'Grades.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Account API, Achievements API, Agencies API, and 54 more. Tagged areas include Company, Reviews, Artificial Intelligence, Reputation, and Software-as-a-Service.


  The Grades.com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Grades.com''s developer surface includes authentication, support, pricing, changelog, getting-started guide, API reference, documentation, and 31 more developer resources.'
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
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Grades.com API Rules
  rule_count: 76
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 16
  slug: grades-com-rules
scopes:
- name: Grades.com Scopes
  scope_count: 12
  slug: grades-com-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.42
      facet: regulatory
      mean: 15.1
      score: 37.9
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 60.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.01
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 45.9
    discoverability: 83.9
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: Grades.com Authentication
  slug: grades-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Grades.com Domain Security
  slug: grades-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Grades.com Vulnerability Disclosure
  slug: grades-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: grades-com-billing-checkout
  slug: grades-com-billing-checkout
- name: grades-com-close-account
  slug: grades-com-close-account
- name: grades-com-create-test-webhook
  slug: grades-com-create-test-webhook
- name: grades-com-export-reviews-csv
  slug: grades-com-export-reviews-csv
- name: grades-com-list-locations-and-stats
  slug: grades-com-list-locations-and-stats
slug: grades-com
tags:
- Company
- Reviews
- Artificial Intelligence
- Reputation
- Software-as-a-Service
website: https://www.grades.com
---
