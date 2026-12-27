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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Community Agentic Access
  operation_count: 9
  slug: community-agentic-access
  summary_line: 9 operations · 9 acting
api_count: 1
apis:
- description: Community's Data Export API allows programmatic retrieval of account data in CSV or JSON formats, including member detail, campaign performance, link click performance, subscription state changes, and
  name: Community Data Export API
  slug: community-data-export-api
- baseURL: https://api.community.com/webhooks/v1/community
  baseurl_source: declared
  description: The member-data API from Community — 4 operation(s) for member-data.
  name: Community Member Data API
  phrasing_intents:
  - id: upsert-member
    intent: Invite or update a member
    question: How do I add a new member to my community?
  - id: upsert-member-custom-data
    intent: Set custom member data
    question: How do I store custom fields on a member?
  - id: opt-out-member
    intent: Opt a member out of messages
    question: How do I stop sending messages to a member?
  - id: change-community-membership
    intent: Add or remove a member from a subcommunity
    question: How do I add a member to a subcommunity?
  phrasing_ops: 4
  slug: community-member-data-api
- baseURL: https://api.community.com/webhooks/v1/community
  baseurl_source: declared
  description: The messaging API from Community — 1 operation(s) for messaging.
  name: Community Messaging API
  phrasing_intents:
  - id: send-message
    intent: Send a direct message to a subscriber
    question: How do I text a subscriber who is not on WhatsApp?
  phrasing_ops: 1
  slug: community-messaging-api
- baseURL: https://api.community.com/webhooks/v1/community
  baseurl_source: declared
  description: The tags API from Community — 4 operation(s) for tags.
  name: Community Tags API
  phrasing_intents:
  - id: tag-create
    intent: Create a Subcommunity
    question: How do I create a Subcommunity for a group of members?
  - id: tag-delete
    intent: Delete a Subcommunity
    question: How do I delete a Subcommunity?
  - id: tag-update
    intent: Update a Subcommunity
    question: How do I rename a Subcommunity?
  - id: tag-keyword-modify
    intent: Add or remove keywords from a Subcommunity
    question: How do I add a keyword to a Subcommunity?
  phrasing_ops: 4
  slug: community-tags-api
artifact_total: 19
asyncapis:
- description: ''
  name: Community Webhooks
  slug: community-webhooks
collections:
- collection_type: open
  name: Async REST member-data API
  slug: open-community-member-data-api
- collection_type: open
  name: Async REST member-data messaging API
  slug: open-community-messaging-api
- collection_type: open
  name: Async REST member-data tags API
  slug: open-community-tags-api
common:
- group: other
  href: https://artifacts.apis.io/community/capabilities/community-capability-edges.yml
  title: Community Business Capability Map
  type: CapabilityMap
  url: capabilities/community-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.community.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.community.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.community.com/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.community.com/reference/getting-started-with-your-api
- group: agent
  href: https://artifacts.apis.io/community/llms/community-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/community-llms.txt
- group: agent
  href: https://artifacts.apis.io/community/mcp/community-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/community-mcp.yml
- group: other
  href: https://artifacts.apis.io/community/overlays/community-async-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/community-async-overlay.yaml
- group: design
  href: https://artifacts.apis.io/community/conformance/community-conformance.yml
  title: ''
  type: Conformance
  url: conformance/community-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.community.com/
- group: design
  href: https://artifacts.apis.io/community/errors/community-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/community-problem-types.yml
- group: design
  href: https://artifacts.apis.io/community/lifecycle/community-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/community-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/community/conventions/community-conventions.yml
  title: ''
  type: Conventions
  url: conventions/community-conventions.yml
- group: design
  href: https://artifacts.apis.io/community/data-model/community-data-model.yml
  title: ''
  type: DataModel
  url: data-model/community-data-model.yml
- group: design
  href: https://artifacts.apis.io/community/asyncapi/community-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/community-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/community/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/community/agentic-access/community-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/community-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/community/security/community-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/community-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/community/security/community-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/community-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/community/scopes/community-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/community-scopes.yml
- group: auth
  href: https://artifacts.apis.io/community/authentication/community-authentication.yml
  title: ''
  type: Authentication
  url: authentication/community-authentication.yml
- group: build
  href: https://artifacts.apis.io/community/packages/community-packages.yml
  title: ''
  type: Packages
  url: packages/community-packages.yml
- group: commercial
  href: https://artifacts.apis.io/community/plans/community-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/community-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/community/rate-limits/community-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/community-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://community.com/blog
- group: operate
  title: ''
  type: Support
  url: https://community.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://community.com/pricing
- group: start
  title: ''
  type: Login
  url: https://community.com/login
- group: start
  title: ''
  type: SignUp
  url: https://community.com/signup/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://community.com/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://community.com/
- group: commercial
  href: https://artifacts.apis.io/community/terms/community-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/community-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/community/privacy/community-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/community-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/community/eligibility/community-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/community-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/community/ai-preferences/community-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/community-ai-preferences.yml
created: '2026-07-17'
description: 'Community is a conversational messaging platform that lets brands, creators, artists, sports teams, media companies, and political organizations reach their audiences directly over SMS, MMS, WhatsApp, Apple Messages for Business, and RCS. Founded in 2019 and remote-first, Community pairs a campaign-and-flows product with a developer surface: an Async REST API to send Direct Messages, create and update members, set custom member data, manage subcommunities (tags), and opt members out; a Data Export API for member, campaign, and link analytics snapshots; and outbound webhooks for inbound/outbound messages and member lifecycle events. API access is provisioned per account by the Community team rather than self-serve.'
finops:
- has_sources: true
  method: derived
  name: Community Finops
  primary_unit: ''
  service_category: ''
  slug: community-finops
  template: true
image: https://community.com/og-image.jpg
layout: provider
modified: '2026-08-13'
name: Community
nav: Providers
network: true
overview: 'Community publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Member Data API, Messaging API, Tags API, and 1 more. Tagged areas include Messaging, SMS, Communications, Marketing, and Creators.


  The Community catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Community''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, pricing, and 29 more developer resources.'
plans:
- name: Community Plans Pricing
  plan_count: 3
  slug: community-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Community Rate Limits
  slug: community-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Community API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: community-rules
scopes:
- name: Community Scopes
  scope_count: 0
  slug: community-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 20.4
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.86
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 54.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/community/community-2026-07-25T210140.png
security:
- kind: authentication
  name: Community Authentication
  slug: community-authentication
  summary_line: http/oauth2/apiKey · 3 schemes
- kind: domain-security
  name: Community Domain Security
  slug: community-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Community Trust Center
  slug: community-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Onboard and segment a Community member
  slug: community-onboard-and-segment-member
  url: https://artifacts.apis.io/community/skills/community-onboard-and-segment-member.md
- name: Send a direct message to a Community member
  slug: community-send-direct-message
  url: https://artifacts.apis.io/community/skills/community-send-direct-message.md
slug: community
tags:
- Messaging
- SMS
- Communications
- Marketing
- Creators
- Webhook
- Company
website: https://community.com/
---
