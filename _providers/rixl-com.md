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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 141
  human_in_the_loop: 6
  name: Rixl Agentic Access
  operation_count: 238
  slug: rixl-com-agentic-access
  summary_line: 238 operations · 141 acting · 6 human-in-the-loop
api_count: 1
apis:
- description: Customer‑facing REST API for the Rixl platform providing video and image upload, processing, delivery, and analytics.
  name: Rixl Cloud API
  slug: rixl-cloud-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Authorization policies and identity assignments.
  name: Rixl Access Policies API
  slug: rixl-com-access-policies-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Audit records of actions taken in an organization.
  name: Rixl Activity API
  slug: rixl-com-activity-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Create and manage API keys.
  name: Rixl API Keys API
  slug: rixl-com-api-keys-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Manage audio tracks attached to videos.
  name: Rixl Audio Tracks API
  slug: rixl-com-audio-tracks-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Create many video and image uploads in one call, for migrations from other platforms.
  name: Rixl Batch Uploads API
  slug: rixl-com-batch-uploads-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Blog posts and subscriber broadcasts.
  name: Rixl Blog API
  slug: rixl-com-blog-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Define chapter markers within videos.
  name: Rixl Chapters API
  slug: rixl-com-chapters-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Server-to-server client credentials.
  name: Rixl Client Credentials API
  slug: rixl-com-client-credentials-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Verify and manage organization custom domains.
  name: Rixl Custom Domains API
  slug: rixl-com-custom-domains-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Aggregated dashboard metrics.
  name: Rixl Dashboards API
  slug: rixl-com-dashboards-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Transactional and notification email delivery.
  name: Rixl Email API
  slug: rixl-com-email-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Track and query raw analytics events.
  name: Rixl Events API
  slug: rixl-com-events-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Reach and engagement metrics for feeds.
  name: Rixl Feed Analytics API
  slug: rixl-com-feed-analytics-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Organize content into feeds.
  name: Rixl Feeds API
  slug: rixl-com-feeds-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Conversion funnel analysis.
  name: Rixl Funnels API
  slug: rixl-com-funnels-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Interaction and attention heatmaps.
  name: Rixl Heatmaps API
  slug: rixl-com-heatmaps-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Views and engagement metrics for images.
  name: Rixl Image Analytics API
  slug: rixl-com-image-analytics-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Upload, manage, and deliver images.
  name: Rixl Images API
  slug: rixl-com-images-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Invite people into organizations by email, and accept or decline invitations.
  name: Rixl Invitations API
  slug: rixl-com-invitations-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Invoices and billing history.
  name: Rixl Invoices API
  slug: rixl-com-invoices-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Available languages for media localization.
  name: Rixl Languages API
  slug: rixl-com-languages-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Organization membership and roles.
  name: Rixl Memberships API
  slug: rixl-com-memberships-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Per-organization usage and payment email preferences.
  name: Rixl Notification preferences API
  slug: rixl-com-notification-preferences-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Send and verify one-time login codes.
  name: Rixl One-Time Passcodes API
  slug: rixl-com-one-time-passcodes-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Organizations the signed-in user belongs to, their profile and audit events.
  name: Rixl Organizations API
  slug: rixl-com-organizations-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Register and authenticate with WebAuthn passkeys.
  name: Rixl Passkeys API
  slug: rixl-com-passkeys-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Payment methods and charges.
  name: Rixl Payments API
  slug: rixl-com-payments-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Available pricing plans.
  name: Rixl Plans API
  slug: rixl-com-plans-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Platform-level authentication.
  name: Rixl Platform Auth API
  slug: rixl-com-platform-auth-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Engagement and performance metrics for posts.
  name: Rixl Post Analytics API
  slug: rixl-com-post-analytics-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Create and manage posts.
  name: Rixl Posts API
  slug: rixl-com-posts-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Projects that group content and settings.
  name: Rixl Projects API
  slug: rixl-com-projects-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Live, real-time activity metrics.
  name: Rixl Realtime API
  slug: rixl-com-realtime-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Sales and revenue records.
  name: Rixl Sales API
  slug: rixl-com-sales-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Sign in, refresh, and revoke access and refresh tokens.
  name: Rixl Sign Ins API
  slug: rixl-com-sign-ins-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Connect and manage social and external login providers.
  name: Rixl Social Providers API
  slug: rixl-com-social-providers-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Create and manage subscriptions.
  name: Rixl Subscriptions API
  slug: rixl-com-subscriptions-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Manage subtitle and caption tracks.
  name: Rixl Subtitles API
  slug: rixl-com-subtitles-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Messages exchanged on a support ticket.
  name: Rixl Support Chat API
  slug: rixl-com-support-chat-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Raise, track, and close customer support tickets.
  name: Rixl Support Tickets API
  slug: rixl-com-support-tickets-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Metered usage and quotas.
  name: Rixl Usage API
  slug: rixl-com-usage-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: User profiles, names, and account details.
  name: Rixl Users API
  slug: rixl-com-users-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Playback and engagement metrics for videos.
  name: Rixl Video Analytics API
  slug: rixl-com-video-analytics-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Upload, manage, and deliver videos.
  name: Rixl Videos API
  slug: rixl-com-videos-api
- baseURL: https://api.rixl.com
  baseurl_source: declared
  description: Outbound webhook endpoints and signed delivery notifications.
  name: Rixl Webhooks API
  slug: rixl-com-webhooks-api
artifact_total: 58
common:
- group: other
  href: https://artifacts.apis.io/rixl-com/capabilities/rixl-com-capability-edges.yml
  title: Rixl Business Capability Map
  type: CapabilityMap
  url: capabilities/rixl-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rixl-com/agentic-access/rixl-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rixl-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rixl-com/plans/rixl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rixl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rixl-com/rules/rixl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rixl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rixl-com/json-ld/rixl-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rixl-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rixl-com/vocabulary/rixl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rixl-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rixl-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rixl-com/data-model/rixl-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rixl-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rixl-com/conventions/rixl-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rixl-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/rixl-com/conventions/rixl-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rixl-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://rixl.com/security
- group: auth
  href: https://artifacts.apis.io/rixl-com/authentication/rixl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rixl-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/rixl-com/lifecycle/rixl-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rixl-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rixl-com/lifecycle/rixl-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rixl-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rixl-com/errors/rixl-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rixl-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rixl-com/conformance/rixl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rixl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rixl-com/llms/rixl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rixl-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/rixl-com/well-known/rixl-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rixl-com-security.txt
- group: auth
  href: https://artifacts.apis.io/rixl-com/well-known/rixl-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rixl-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/rixl-com/well-known/rixl-com-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rixl-com-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/rixl-com/well-known/rixl-com-dash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rixl-com-dash-security.txt
- group: auth
  href: https://artifacts.apis.io/rixl-com/well-known/rixl-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rixl-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/rixl-com/well-known/rixl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rixl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rixl-com/hosts/rixl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rixl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rixl-com/vendors/rixl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rixl-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/rixl-com/packages/rixl-com-packages.yml
  title: ''
  type: SDKs
  url: packages/rixl-com-packages.yml
- group: build
  href: https://artifacts.apis.io/rixl-com/packages/rixl-com-packages.yml
  title: ''
  type: Packages
  url: packages/rixl-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://rixl.com/products/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rixl.com/terms
- group: operate
  title: ''
  type: Support
  url: https://rixl.com/support
- group: auth
  title: ''
  type: Security
  url: https://rixl.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rixl.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://rixl.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rixlhq
- group: operate
  title: ''
  type: ChangeLog
  url: https://rixl.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://rixl.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.rixl.com/home/dashboard/guide
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.rixl.com`
- group: docs
  title: ''
  type: APIReference
  url: https://developers.rixl.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/rixl-com/security/rixl-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rixl-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rixl-com/security/rixl-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rixl-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rixl-com/security/rixl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rixl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rixl.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.rixl.com
created: '2026-12-10'
description: Rixl provides a media infrastructure platform enabling teams to build video, image, and feed experiences. The service offers scalable APIs for content ingestion, processing, storage, and delivery, supporting real‑time streaming, transcoding, and asset management across cloud environments.
image: https://rixl.com/og/home/image.png
jsonld:
- class_count: 120
  name: Rixl Com Context
  property_count: 251
  slug: rixl-com-context
layout: provider
modified: '2026-12-10'
name: Rixl
nav: Providers
network: true
overview: 'Rixl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 46 APIs, including Access Policies API, Activity API, API Keys API, and 43 more. Tagged areas include Media, Video, Image, and Streaming.


  The Rixl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rixl''s developer surface includes authentication, support, changelog, engineering blog, getting-started guide, API reference, documentation, and 37 more developer resources.'
plans:
- name: Rixl Plans Pricing
  plan_count: 1
  slug: rixl-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Rixl API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 10
  slug: rixl-com-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.8
    catalog_earned_first_party: 8.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 64.5
    discoverability: 76.8
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 45
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rixl Authentication
  slug: rixl-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rixl Domain Security
  slug: rixl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Rixl Vulnerability Disclosure
  slug: rixl-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rixl Trust Center
  slug: rixl-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: rixl-com-create-and-test-webhook-endpoint
  slug: rixl-com-create-and-test-webhook-endpoint
  url: https://artifacts.apis.io/rixl-com/skills/rixl-com-create-and-test-webhook-endpoint.md
- name: rixl-com-create-project-with-custom-domain
  slug: rixl-com-create-project-with-custom-domain
  url: https://artifacts.apis.io/rixl-com/skills/rixl-com-create-project-with-custom-domain.md
- name: rixl-com-manage-subscription
  slug: rixl-com-manage-subscription
  url: https://artifacts.apis.io/rixl-com/skills/rixl-com-manage-subscription.md
- name: rixl-com-update-user-profile
  slug: rixl-com-update-user-profile
  url: https://artifacts.apis.io/rixl-com/skills/rixl-com-update-user-profile.md
slug: rixl-com
tags:
- Media
- Video
- Image
- Streaming
website: https://rixl.com
---
