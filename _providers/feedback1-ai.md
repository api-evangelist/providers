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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 1
  name: Feedback1 Agentic Access
  operation_count: 148
  slug: feedback1-ai-agentic-access
  summary_line: 148 operations · 75 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: CRM accounts (companies/organizations)
  name: Feedback1 Accounts API
  slug: feedback1-ai-accounts-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: Manage API keys for authentication
  name: Feedback1 API Keys API
  slug: feedback1-ai-api-keys-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: The banners-public API from Feedback1 — 3 operation(s) for banners-public.
  name: Feedback1 Banners Public API
  slug: feedback1-ai-banners-public-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: Product changelog entries
  name: Feedback1 Changelog API
  slug: feedback1-ai-changelog-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: CRM contacts (people)
  name: Feedback1 Contacts API
  slug: feedback1-ai-contacts-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: CRM deals/opportunities
  name: Feedback1 Deals API
  slug: feedback1-ai-deals-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: Feature requests and roadmap items
  name: Feedback1 Features API
  slug: feedback1-ai-features-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: Customer feedback management
  name: Feedback1 Feedback API
  slug: feedback1-ai-feedback-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: Product management
  name: Feedback1 Products API
  slug: feedback1-ai-products-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: The public-forms API from Feedback1 — 2 operation(s) for public-forms.
  name: Feedback1 Public Forms API
  slug: feedback1-ai-public-forms-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: Public roadmap
  name: Feedback1 Roadmap API
  slug: feedback1-ai-roadmap-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: The roadmap-public API from Feedback1 — 4 operation(s) for roadmap-public.
  name: Feedback1 Roadmap Public API
  slug: feedback1-ai-roadmap-public-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: The userportal-public API from Feedback1 — 45 operation(s) for userportal-public.
  name: Feedback1 Userportal Public API
  slug: feedback1-ai-userportal-public-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: Webhook management
  name: Feedback1 Webhooks API
  slug: feedback1-ai-webhooks-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: The widgets-public API from Feedback1 — 23 operation(s) for widgets-public.
  name: Feedback1 Widgets Public API
  slug: feedback1-ai-widgets-public-api
- baseURL: https://app.feedback1.ai/api/v1
  baseurl_source: declared
  description: YouTrack app issue card and State workflow
  name: Feedback1 You Track API
  slug: feedback1-ai-youtrack-api
artifact_total: 70
common:
- group: other
  href: https://artifacts.apis.io/feedback1-ai/capabilities/feedback1-ai-capability-edges.yml
  title: Feedback1 Business Capability Map
  type: CapabilityMap
  url: capabilities/feedback1-ai-capability-edges.yml
- group: start
  title: ''
  type: Login
  url: https://app.feedback1.ai/auth/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://feedback1.ai/docs/integrations/mcp
- group: agent
  href: https://artifacts.apis.io/feedback1-ai/agentic-access/feedback1-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/feedback1-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/feedback1-ai/plans/feedback1-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedback1-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/feedback1-ai/rules/feedback1-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/feedback1-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/feedback1-ai/json-ld/feedback1-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feedback1-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/feedback1-ai/vocabulary/feedback1-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feedback1-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/feedback1-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/feedback1-ai/data-model/feedback1-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feedback1-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/feedback1-ai/conventions/feedback1-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/feedback1-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/feedback1-ai/security/feedback1-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/feedback1-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/feedback1-ai/authentication/feedback1-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feedback1-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/feedback1-ai/errors/feedback1-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/feedback1-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/feedback1-ai/conformance/feedback1-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedback1-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedback1-ai/llms/feedback1-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedback1-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/feedback1-ai/well-known/feedback1-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/feedback1-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/feedback1-ai/well-known/feedback1-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedback1-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedback1-ai/hosts/feedback1-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedback1-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedback1-ai/vendors/feedback1-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedback1-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedback1.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://feedback1.ai/features/help-center
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback1.ai/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedback1.ai/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback1.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://feedback1.ai/docs/integrations/api
- group: auth
  href: https://artifacts.apis.io/feedback1-ai/security/feedback1-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/feedback1-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/feedback1-ai/security/feedback1-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedback1-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedback1.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://feedback1.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://feedback1.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://feedback1.ai/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://feedback1.ai/api/mcp
  - status: 401
    url: https://api.feedback1.ai/api/mcp
  - status: 401
    url: https://app.feedback1.ai/api/mcp
  - status: 200
    url: https://feedback1.ai/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Feedback1 provides a platform for software teams to collect customer feedback, prioritize features with AI, and publish public roadmaps. It offers widgets, portals, email and API intake, AI clustering of requests, CRM‑weighted prioritization, and notification of requesters when features ship. Plans start at $99/month with a free trial.
image: https://feedback1.ai/marketing/og-image.jpg
json_schemas:
- name: AccountCreate
  property_count: 8
  slug: feedback1-ai-account-create
- name: AccountListResponse
  property_count: 5
  slug: feedback1-ai-account-list-response
- name: AccountResponse
  property_count: 11
  slug: feedback1-ai-account-response
- name: AccountUpdate
  property_count: 8
  slug: feedback1-ai-account-update
- name: ApiKeyCreate
  property_count: 4
  slug: feedback1-ai-api-key-create
- name: ApiKeyCreated
  property_count: 9
  slug: feedback1-ai-api-key-created
- name: ApiKeyList
  property_count: 2
  slug: feedback1-ai-api-key-list
- name: ApiKeyResponse
  property_count: 12
  slug: feedback1-ai-api-key-response
- name: ApiKeyUpdate
  property_count: 3
  slug: feedback1-ai-api-key-update
- name: CommentResponse
  property_count: 5
  slug: feedback1-ai-app-api-public-api-features-comment-response
- name: ChangelogEntryResponse
  property_count: 9
  slug: feedback1-ai-changelog-entry-response
- name: ChangelogListResponse
  property_count: 5
  slug: feedback1-ai-changelog-list-response
- name: ContactCreate
  property_count: 10
  slug: feedback1-ai-contact-create
- name: DealCreate
  property_count: 8
  slug: feedback1-ai-deal-create
- name: DealListResponse
  property_count: 5
  slug: feedback1-ai-deal-list-response
- name: DealResponse
  property_count: 14
  slug: feedback1-ai-deal-response
- name: DealUpdate
  property_count: 9
  slug: feedback1-ai-deal-update
- name: FeatureBatchUpdate
  property_count: 4
  slug: feedback1-ai-feature-batch-update
- name: FeatureCreate
  property_count: 5
  slug: feedback1-ai-feature-create
- name: FeatureListResponse
  property_count: 5
  slug: feedback1-ai-feature-list-response
- name: FeatureUpdate
  property_count: 6
  slug: feedback1-ai-feature-update
- name: FormSubmission
  property_count: 5
  slug: feedback1-ai-form-submission
- name: IssueStateResponse
  property_count: 2
  slug: feedback1-ai-issue-state-response
- name: IssueStateUpdate
  property_count: 3
  slug: feedback1-ai-issue-state-update
- name: ProductAuthSettings
  property_count: 12
  slug: feedback1-ai-product-auth-settings
- name: ProductListResponse
  property_count: 5
  slug: feedback1-ai-product-list-response
- name: ProductResponse
  property_count: 7
  slug: feedback1-ai-product-response
- name: PublicBannersResponse
  property_count: 1
  slug: feedback1-ai-public-banners-response
- name: PublicFeatureResponse
  property_count: 12
  slug: feedback1-ai-public-feature-response
- name: PublicFeature
  property_count: 20
  slug: feedback1-ai-public-feature
- name: PublicFeedbackResponse
  property_count: 19
  slug: feedback1-ai-public-feedback-response
- name: PublicFormResponse
  property_count: 8
  slug: feedback1-ai-public-form-response
- name: PublicFormSubmitResponse
  property_count: 6
  slug: feedback1-ai-public-form-submit-response
- name: RoadmapColumnListResponse
  property_count: 1
  slug: feedback1-ai-roadmap-column-list-response
- name: RoadmapResponse
  property_count: 3
  slug: feedback1-ai-roadmap-response
- name: UserPortalSettings
  property_count: 35
  slug: feedback1-ai-user-portal-settings
- name: WebhookCreate
  property_count: 4
  slug: feedback1-ai-webhook-create
- name: WebhookCreated
  property_count: 8
  slug: feedback1-ai-webhook-created
- name: WebhookDeliveryList
  property_count: 3
  slug: feedback1-ai-webhook-delivery-list
- name: WebhookResponse
  property_count: 10
  slug: feedback1-ai-webhook-response
- name: WebhookTestResponse
  property_count: 5
  slug: feedback1-ai-webhook-test-response
- name: WebhookUpdate
  property_count: 5
  slug: feedback1-ai-webhook-update
- name: WidgetFeedbackSubmission
  property_count: 17
  slug: feedback1-ai-widget-feedback-submission
jsonld:
- class_count: 120
  name: Feedback1 Ai Context
  property_count: 265
  slug: feedback1-ai-context
layout: provider
modified: '2026-11-07'
name: Feedback1
nav: Providers
network: true
overview: 'Feedback1 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accounts API, API Keys API, Banners Public API, and 13 more. Tagged areas include Feedback, Roadmaps, Artificial Intelligence, Software-as-a-Service, and Customer Success.


  The Feedback1 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Feedback1''s developer surface includes getting-started guide, authentication, support, changelog, API reference, documentation, pricing, and 25 more developer resources.'
plans:
- name: Feedback1 Plans Pricing
  plan_count: 2
  slug: feedback1-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Feedback1 API Rules
  rule_count: 52
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 11
  slug: feedback1-ai-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.72
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 52.7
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Feedback1 Authentication
  slug: feedback1-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Feedback1 Domain Security
  slug: feedback1-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Feedback1 Vulnerability Disclosure
  slug: feedback1-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: feedback1-ai-contact-management
  slug: feedback1-ai-contact-management
  url: https://artifacts.apis.io/feedback1-ai/skills/feedback1-ai-contact-management.md
- name: feedback1-ai-create-and-test-webhook
  slug: feedback1-ai-create-and-test-webhook
  url: https://artifacts.apis.io/feedback1-ai/skills/feedback1-ai-create-and-test-webhook.md
- name: feedback1-ai-feedback-management
  slug: feedback1-ai-feedback-management
  url: https://artifacts.apis.io/feedback1-ai/skills/feedback1-ai-feedback-management.md
- name: feedback1-ai-list-and-create-account-deals
  slug: feedback1-ai-list-and-create-account-deals
  url: https://artifacts.apis.io/feedback1-ai/skills/feedback1-ai-list-and-create-account-deals.md
slug: feedback1-ai
tags:
- Feedback
- Roadmaps
- Artificial Intelligence
- Software-as-a-Service
- Customer Success
website: https://feedback1.ai/
---
