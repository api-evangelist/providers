---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 124
  human_in_the_loop: 10
  name: Autoposting.ai Agentic Access
  operation_count: 187
  slug: autoposting-ai-agentic-access
  summary_line: 187 operations · 124 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Create and manage AI agents that autonomously generate and schedule content, trigger runs, inspect outputs, and track statistics.
  name: Autoposting.ai Agents API
  slug: autoposting-ai-agents-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Create, list, update, and revoke API keys for programmatic access to the Autoposting.ai API.
  name: Autoposting.ai API Keys API
  slug: autoposting-ai-api-keys-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Signup, login, logout, social login, profile management, email change, and session management.
  name: Autoposting.ai Auth API
  slug: autoposting-ai-auth-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Manage subscriptions, credits, plan changes, billing history, and the customer portal.
  name: Autoposting.ai Billing API
  slug: autoposting-ai-billing-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Create, list, update, delete, and reorder brands. Each brand maps to a set of social media accounts.
  name: Autoposting.ai Brands API
  slug: autoposting-ai-brands-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Create, manage, and AI-generate carousel posts for LinkedIn and other platforms.
  name: Autoposting.ai Carousels API
  slug: autoposting-ai-carousels-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Upload, manage, render, and publish video clips, including multipart upload, AI candidate generation, and credit billing.
  name: Autoposting.ai Clips API
  slug: autoposting-ai-clips-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Knowledge bases, document ingestion, semantic search, and AI content idea generation.
  name: Autoposting.ai Knowledge Base API
  slug: autoposting-ai-knowledge-base-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: List, read, and manage in-app notifications and notification preferences.
  name: Autoposting.ai Notifications API
  slug: autoposting-ai-notifications-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Create, list, update, and delete organizations (workspaces), including a safeguarded deletion flow with a grace period.
  name: Autoposting.ai Organizations API
  slug: autoposting-ai-organizations-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Connect social media accounts via OAuth and manage platform tokens for X, LinkedIn, Instagram, Threads, and YouTube.
  name: Autoposting.ai Platform OAuth API
  slug: autoposting-ai-platform-oauth-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Create, manage, schedule, publish, and AI-enhance posts across platforms.
  name: Autoposting.ai Posts API
  slug: autoposting-ai-posts-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Manage team members, invitations, invite links, permission groups, brand-level overrides, ownership transfers, and allowed email domains.
  name: Autoposting.ai Teams API
  slug: autoposting-ai-teams-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Usage summaries, token breakdowns, feature access, onboarding progress, and account management endpoints.
  name: Autoposting.ai Usage API
  slug: autoposting-ai-usage-api
- baseURL: https://app.autoposting.ai/api-proxy
  baseurl_source: declared
  description: Configure outbound webhook endpoints to receive real-time event notifications from Autoposting.ai.
  name: Autoposting.ai Webhooks API
  slug: autoposting-ai-webhooks-api
artifact_total: 65
asyncapis:
- description: ''
  name: Autoposting Ai Webhooks
  slug: autoposting-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/autoposting-ai/capabilities/autoposting-ai-capability-edges.yml
  title: Autoposting.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/autoposting-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/autoposting-ai/agentic-access/autoposting-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autoposting-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/autoposting-ai/plans/autoposting-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autoposting-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autoposting-ai/rules/autoposting-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/autoposting-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/autoposting-ai/json-ld/autoposting-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autoposting-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/autoposting-ai/vocabulary/autoposting-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autoposting-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autoposting-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autoposting-ai/asyncapi/autoposting-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autoposting-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/autoposting-ai/data-model/autoposting-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autoposting-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/autoposting-ai/cli/autoposting-ai-cli.yml
  title: ''
  type: CLI
  url: cli/autoposting-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/autoposting-ai/authentication/autoposting-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autoposting-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/autoposting-ai/errors/autoposting-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autoposting-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autoposting-ai/conformance/autoposting-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autoposting-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autoposting-ai/llms/autoposting-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoposting-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/autoposting-ai/a2a/autoposting-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/autoposting-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/autoposting-ai/well-known/autoposting-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoposting-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoposting-ai/hosts/autoposting-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoposting-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/autoposting-ai/vendors/autoposting-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autoposting-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/autoposting-ai/packages/autoposting-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/autoposting-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/autoposting-ai/packages/autoposting-ai-packages.yml
  title: ''
  type: Packages
  url: packages/autoposting-ai-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.autoposting.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.autoposting.ai/signup
- group: auth
  title: ''
  type: Security
  url: https://autoposting.ai/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://autoposting.ai/solutions/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://autoposting.ai/changelog
- group: auth
  href: https://artifacts.apis.io/autoposting-ai/security/autoposting-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autoposting-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autoposting-ai/security/autoposting-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoposting-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autoposting.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://autoposting.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://autoposting.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://autoposting.ai/tutorial
- group: commercial
  title: ''
  type: Pricing
  url: https://autoposting.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autoposting.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autoposting.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://autoposting.ai/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://autoposting.ai/status
- group: commercial
  href: https://artifacts.apis.io/autoposting-ai/terms/autoposting-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autoposting-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autoposting-ai/privacy/autoposting-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autoposting-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autoposting-ai/eligibility/autoposting-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autoposting-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/autoposting-ai/ai-preferences/autoposting-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/autoposting-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/autoposting-ai/data-license/autoposting-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autoposting-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.autoposting.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.autoposting.ai/.well-known/skills/index.json
created: '2026-11-02'
description: Autoposting.ai provides an AI‑powered social media automation platform that generates engaging content, schedules posts across multiple platforms, and offers smart reposting, carousel creation, video clipping, and self‑learning AI that adapts to your brand. It includes a developer‑focused CLI, MCP server integration, REST API and webhooks for programmatic access, as well as team collaboration tools, analytics, and a visual content calendar. The service targets creators, marketers, agencies, and developers seeking to streamline multi‑channel publishing with AI assistance.
finops:
- has_sources: true
  method: derived
  name: Autoposting.ai Finops
  primary_unit: subscription
  service_category: ''
  slug: autoposting-ai-finops
  template: false
image: https://autoposting.ai/og-image.webp
json_schemas:
- name: Agent
  property_count: 15
  slug: autoposting-ai-agent
- name: ApiKey
  property_count: 9
  slug: autoposting-ai-api-key
- name: AuthSession
  property_count: 2
  slug: autoposting-ai-auth-session
- name: BillingStatus
  property_count: 8
  slug: autoposting-ai-billing-status
- name: Brand
  property_count: 9
  slug: autoposting-ai-brand
- name: Carousel
  property_count: 8
  slug: autoposting-ai-carousel
- name: CarouselSummary
  property_count: 6
  slug: autoposting-ai-carousel-summary
- name: Clip
  property_count: 9
  slug: autoposting-ai-clip
- name: CreditBalance
  property_count: 3
  slug: autoposting-ai-credit-balance
- name: CreditPurchaseResult
  property_count: 4
  slug: autoposting-ai-credit-purchase-result
- name: CreditSummary
  property_count: 5
  slug: autoposting-ai-credit-summary
- name: Domain
  property_count: 3
  slug: autoposting-ai-domain
- name: Idea
  property_count: 5
  slug: autoposting-ai-idea
- name: Invitation
  property_count: 4
  slug: autoposting-ai-invitation
- name: InviteLink
  property_count: 6
  slug: autoposting-ai-invite-link
- name: KbDocument
  property_count: 5
  slug: autoposting-ai-kb-document
- name: KnowledgeBase
  property_count: 5
  slug: autoposting-ai-knowledge-base
- name: Member
  property_count: 8
  slug: autoposting-ai-member
- name: NotificationItem
  property_count: 7
  slug: autoposting-ai-notification-item
- name: NotificationPreferences
  property_count: 2
  slug: autoposting-ai-notification-preferences
- name: OAuthConnection
  property_count: 7
  slug: autoposting-ai-oauth-connection
- name: OAuthRedirect
  property_count: 2
  slug: autoposting-ai-oauth-redirect
- name: Organization
  property_count: 5
  slug: autoposting-ai-organization
- name: PermissionGroup
  property_count: 4
  slug: autoposting-ai-permission-group
- name: PlanChangeResult
  property_count: 3
  slug: autoposting-ai-plan-change-result
- name: PlatformAuthStatus
  property_count: 3
  slug: autoposting-ai-platform-auth-status
- name: PlatformToken
  property_count: 7
  slug: autoposting-ai-platform-token
- name: Post
  property_count: 15
  slug: autoposting-ai-post
- name: SearchResult
  property_count: 4
  slug: autoposting-ai-search-result
- name: Session
  property_count: 5
  slug: autoposting-ai-session
- name: SlideInput
  property_count: 3
  slug: autoposting-ai-slide-input
- name: UsageSummary
  property_count: 6
  slug: autoposting-ai-usage-summary
- name: UserProfile
  property_count: 6
  slug: autoposting-ai-user-profile
- name: VerifyCheckoutResult
  property_count: 3
  slug: autoposting-ai-verify-checkout-result
- name: WebhookDelivery
  property_count: 6
  slug: autoposting-ai-webhook-delivery
- name: WebhookEventType
  property_count: 0
  slug: autoposting-ai-webhook-event-type
- name: Webhook
  property_count: 7
  slug: autoposting-ai-webhook
jsonld:
- class_count: 70
  name: Autoposting Ai Context
  property_count: 163
  slug: autoposting-ai-context
layout: provider
modified: '2026-11-02'
name: Autoposting.ai
nav: Providers
network: true
overview: 'Autoposting.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agents API, API Keys API, Auth API, and 12 more. Tagged areas include Artificial Intelligence, Social Media, Automation, Marketing, and Developer Tools.


  The Autoposting.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Autoposting.ai''s developer surface includes CLI, authentication, support, signup flow, changelog, documentation, API reference, and 36 more developer resources.'
plans:
- name: Autoposting.ai Plans Pricing
  plan_count: 3
  slug: autoposting-ai-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Autoposting.ai API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 9
  slug: autoposting-ai-rules
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.1
  coverage:
    artifact_dirs: 40
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/autoposting-ai/autoposting-ai-2026-12-08T193417.png
security:
- kind: authentication
  name: Autoposting.ai Authentication
  slug: autoposting-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Autoposting.ai Domain Security
  slug: autoposting-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Autoposting.ai Vulnerability Disclosure
  slug: autoposting-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: autoposting-ai-create-and-retrieve-brand
  slug: autoposting-ai-create-and-retrieve-brand
  url: https://artifacts.apis.io/autoposting-ai/skills/autoposting-ai-create-and-retrieve-brand.md
- name: autoposting-ai-create-and-test-webhook
  slug: autoposting-ai-create-and-test-webhook
  url: https://artifacts.apis.io/autoposting-ai/skills/autoposting-ai-create-and-test-webhook.md
- name: autoposting-ai-create-and-verify-billing-checkout
  slug: autoposting-ai-create-and-verify-billing-checkout
  url: https://artifacts.apis.io/autoposting-ai/skills/autoposting-ai-create-and-verify-billing-checkout.md
- name: autoposting-ai-delete-organization
  slug: autoposting-ai-delete-organization
  url: https://artifacts.apis.io/autoposting-ai/skills/autoposting-ai-delete-organization.md
slug: autoposting-ai
tags:
- Artificial Intelligence
- Social Media
- Automation
- Marketing
- Developer Tools
- Company
website: https://autoposting.ai/
---
