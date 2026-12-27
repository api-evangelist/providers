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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 269
  human_in_the_loop: 4
  name: FoPost Agentic Access
  operation_count: 481
  slug: fopost-com-agentic-access
  summary_line: 481 operations · 269 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Connected social accounts
  name: FoPost Accounts API
  slug: fopost-com-accounts-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Ads, audiences and lead forms across ad networks
  name: FoPost Ads API
  slug: fopost-com-ads-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Performance metrics and audience insights
  name: FoPost Analytics API
  slug: fopost-com-analytics-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Trigger-driven publishing workflows
  name: FoPost Automations API
  slug: fopost-com-automations-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: One message into many conversations, and drip sequences
  name: FoPost Broadcasts API
  slug: fopost-com-broadcasts-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: X (Twitter) communities
  name: FoPost Communities API
  slug: fopost-com-communities-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: The people behind the inbox, and the fields kept about them
  name: FoPost Contacts API
  slug: fopost-com-contacts-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Manage a connected Google Business Profile location
  name: FoPost Google Business API
  slug: fopost-com-google-business-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Comments, mentions and messages on connected accounts
  name: FoPost Inbox API
  slug: fopost-com-inbox-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: The workspace's own answers, pages and files, used to ground replies
  name: FoPost Knowledge API
  slug: fopost-com-knowledge-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Tag and organize posts
  name: FoPost Labels API
  slug: fopost-com-labels-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Upload and manage media files
  name: FoPost Media API
  slug: fopost-com-media-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: OAuth 2.1 for third-party apps
  name: FoPost OAuth API
  slug: fopost-com-oauth-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Recurring posting slots and queue placement
  name: FoPost Posting Queue API
  slug: fopost-com-posting-queue-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Create and manage posts
  name: FoPost Posts API
  slug: fopost-com-posts-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Deliver posts to connected platforms
  name: FoPost Publishing API
  slug: fopost-com-publishing-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: The public catalogue of fill-in post templates
  name: FoPost Templates API
  slug: fopost-com-templates-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Check content and media before a post exists
  name: FoPost Validation API
  slug: fopost-com-validation-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Event notifications for your endpoints
  name: FoPost Webhooks API
  slug: fopost-com-webhooks-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Organize accounts and content
  name: FoPost Workspaces API
  slug: fopost-com-workspaces-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Designs, their versions and exports
  name: FoPost Designs API
  slug: fopost-com-designs-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: The Openapi.json API from FoPost, for openapi.json.
  name: FoPost Openapi.json API
  slug: fopost-com-openapi-json-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Video edit jobs
  name: FoPost Video API
  slug: fopost-com-video-api
- baseURL: https://api.fopost.com
  baseurl_source: declared
  description: Templates, flows, groups, profile and commerce on a WhatsApp Business number
  name: FoPost Whats App API
  slug: fopost-com-whats-app-api
artifact_total: 45
asyncapis:
- description: ''
  name: Fopost Com Webhooks
  slug: fopost-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fopost-com/capabilities/fopost-com-capability-edges.yml
  title: FoPost Business Capability Map
  type: CapabilityMap
  url: capabilities/fopost-com-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://fopost.com/help
- group: agent
  href: https://artifacts.apis.io/fopost-com/agentic-access/fopost-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fopost-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fopost-com/rate-limits/fopost-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fopost-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fopost-com/plans/fopost-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fopost-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fopost-com/rules/fopost-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fopost-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fopost-com/json-ld/fopost-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fopost-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fopost-com/vocabulary/fopost-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fopost-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fopost-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fopost-com/asyncapi/fopost-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fopost-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fopost-com/data-model/fopost-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fopost-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fopost-com/conventions/fopost-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fopost-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fopost-com/conventions/fopost-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fopost-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fopost-com/authentication/fopost-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fopost-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fopost-com/errors/fopost-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fopost-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fopost-com/conformance/fopost-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fopost-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fopost-com/llms/fopost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fopost-com-llms.txt
- group: build
  href: https://artifacts.apis.io/fopost-com/mcp/fopost-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fopost-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fopost-com/mcp/fopost-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fopost-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fopost-com/well-known/fopost-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fopost-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fopost-com/hosts/fopost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fopost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fopost-com/vendors/fopost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fopost-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fopost-com/packages/fopost-com-packages.yml
  title: ''
  type: Packages
  url: packages/fopost-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://fopost.com/api/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://fopost.com/status
- group: build
  title: ''
  type: SDKs
  url: https://fopost.com/api/sdks
- group: operate
  title: ''
  type: Roadmap
  url: https://fopost.com/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://fopost.com/api/media
- group: start
  title: ''
  type: Login
  url: https://fopost.com/dashboard/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fopost
- group: operate
  title: ''
  type: ChangeLog
  url: https://fopost.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://fopost.com/help/collections/getting-started
- group: auth
  href: https://artifacts.apis.io/fopost-com/scopes/fopost-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fopost-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fopost-com/security/fopost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fopost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fopost.com
- group: docs
  title: ''
  type: Documentation
  url: https://fopost.com/docs/api/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://fopost.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fopost.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fopost.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://fopost.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fopost/fopost-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fopost.com/.well-known/agent-skills/index.json
created: '2026-11-22'
description: FoPost provides a unified social media posting platform that enables developers and marketers to schedule, publish, and manage content across multiple networks via a comprehensive set of APIs. Features include posting, scheduling, inbox management, messaging, analytics, advertising, AI‑generated content, media handling, and webhooks. The service offers SDKs and integrations for tools like n8n, Zapier, Make, Terraform, and GitHub Actions, supporting automation and cross‑posting workflows.
image: https://fopost.com/og.png?t=Post+Everywhere+Your+Audience+Is&d=Write+your+post+once+and+FoPost+rewrites+it+for+31+platforms%3A+Instagram%2C+LinkedIn%2C+X%2C+TikTok%2C+YouTube%2C+and+more.+Schedule+it%2C+or+let+AI+agents+publish+for+you.+Try+it+free+for+7+days.&v=1
json_schemas:
- name: BoostPostRequest
  property_count: 12
  slug: fopost-com-boost-post-request
- name: CreateAdRequest
  property_count: 20
  slug: fopost-com-create-ad-request
- name: CreateAdSetRequest
  property_count: 14
  slug: fopost-com-create-ad-set-request
- name: CreateReachFrequencyRequest
  property_count: 10
  slug: fopost-com-create-reach-frequency-request
- name: HomeOverviewResponse
  property_count: 11
  slug: fopost-com-home-overview-response
- name: InboxItem
  property_count: 45
  slug: fopost-com-inbox-item
jsonld:
- class_count: 120
  name: Fopost Com Context
  property_count: 202
  slug: fopost-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fopost.com requiring OAuth.
  name: FoPost MCP Server
  slug: fopost-com-mcp-yml
modified: '2026-12-06'
name: FoPost
nav: Providers
network: true
overview: 'FoPost publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Accounts API, Ads API, Analytics API, and 21 more. Tagged areas include Company, Social Media, API Platform, Automation, and Marketing.


  The FoPost catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FoPost''s developer surface includes support, authentication, changelog, getting-started guide, documentation, pricing, engineering blog, and 35 more developer resources.'
plans:
- name: FoPost Plans Pricing
  plan_count: 4
  slug: fopost-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: FoPost Rate Limits
  slug: fopost-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: FoPost API Rules
  rule_count: 77
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 14
  slug: fopost-com-rules
scopes:
- name: FoPost Scopes
  scope_count: 12
  slug: fopost-com-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.73
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 80.6
    developer_ergonomics: 48.3
    discoverability: 93.3
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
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
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/fopost-com/fopost-com-2026-12-08T210410.png
security:
- kind: authentication
  name: FoPost Authentication
  slug: fopost-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FoPost Domain Security
  slug: fopost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: fopost-com-contact-crud
  slug: fopost-com-contact-crud
  url: https://artifacts.apis.io/fopost-com/skills/fopost-com-contact-crud.md
- name: fopost-com-create-and-test-webhook
  slug: fopost-com-create-and-test-webhook
  url: https://artifacts.apis.io/fopost-com/skills/fopost-com-create-and-test-webhook.md
- name: fopost-com-create-trigger-list-runs
  slug: fopost-com-create-trigger-list-runs
  url: https://artifacts.apis.io/fopost-com/skills/fopost-com-create-trigger-list-runs.md
- name: fopost-com-list-and-view-accounts
  slug: fopost-com-list-and-view-accounts
  url: https://artifacts.apis.io/fopost-com/skills/fopost-com-list-and-view-accounts.md
- name: fopost-com-publish-post-workflow
  slug: fopost-com-publish-post-workflow
  url: https://artifacts.apis.io/fopost-com/skills/fopost-com-publish-post-workflow.md
slug: fopost-com
tags:
- Company
- Social Media
- API Platform
- Automation
- Marketing
website: https://fopost.com
---
