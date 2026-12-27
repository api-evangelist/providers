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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 34.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for FeedBoss AI LinkedIn content generation and management
  name: FeedBoss API
  slug: feedboss-api
- baseURL: https://server.feedboss.ai
  baseurl_source: declared
  description: 'FeedBoss API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FeedBoss API
  slug: feedboss-ai-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/feedboss-ai/plans/feedboss-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedboss-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/feedboss-ai/rules/feedboss-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/feedboss-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/feedboss-ai/json-ld/feedboss-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feedboss-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/feedboss-ai/vocabulary/feedboss-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feedboss-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feedboss-ai/data-model/feedboss-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feedboss-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/feedboss-ai/changelog/feedboss-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/feedboss-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/feedboss-ai/authentication/feedboss-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feedboss-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/feedboss-ai/conformance/feedboss-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedboss-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedboss-ai/llms/feedboss-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedboss-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/feedboss-ai/well-known/feedboss-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedboss-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedboss-ai/hosts/feedboss-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedboss-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedboss-ai/vendors/feedboss-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedboss-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feedboss.ai/terms-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.feedboss.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.feedboss.ai/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.feedboss.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.feedboss.ai/changelog
- group: start
  title: ''
  type: SignUp
  url: https://app.feedboss.ai/signup
- group: auth
  href: https://artifacts.apis.io/feedboss-ai/security/feedboss-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/feedboss-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/feedboss-ai/security/feedboss-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedboss-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedboss.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.feedboss.ai/docs/intro
- group: commercial
  title: ''
  type: Pricing
  url: https://www.feedboss.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.feedboss.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.feedboss.ai/docs/intro
- group: operate
  title: ''
  type: Support
  url: https://www.feedboss.ai/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://feedboss.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.feedboss.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.feedboss.ai/docs/intro
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: FeedBoss provides AI‑powered tools to generate LinkedIn posts, carousels, slide decks, videos and knowledge‑base content. It helps marketers, founders, creators and agencies automate content creation, schedule publishing, and white‑label the experience under their own brand. The platform includes an analytics dashboard, team approvals, and integration with Chrome extensions to streamline LinkedIn growth.
image: https://feedboss.ai/og-image.jpg
json_schemas:
- name: GetApiV1AiConversationListWorkspaceidResponse
  property_count: 14
  slug: feedboss-ai-get-api-v1-ai-conversation-list-workspaceid-response
- name: GetApiV1AiConversationPostsTimelineWorkspaceidResponse
  property_count: 32
  slug: feedboss-ai-get-api-v1-ai-conversation-posts-timeline-workspaceid-response
- name: GetApiV1AiConversationRecentPostsWorkspaceidResponse
  property_count: 25
  slug: feedboss-ai-get-api-v1-ai-conversation-recent-posts-workspaceid-response
- name: PostContentCalendarGenerateWorkspaceidRequest
  property_count: 6
  slug: feedboss-ai-post-content-calendar-generate-workspaceid-request
- name: PostGenerateBatchPostsWorkspaceidResponse
  property_count: 4
  slug: feedboss-ai-post-generate-batch-posts-workspaceid-response
- name: PostGeneratePostWorkspaceidRequest
  property_count: 4
  slug: feedboss-ai-post-generate-post-workspaceid-request
jsonld:
- class_count: 31
  name: Feedboss Ai Context
  property_count: 39
  slug: feedboss-ai-context
layout: provider
modified: '2026-11-07'
name: FeedBoss
nav: Providers
network: true
overview: 'FeedBoss is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, Content Automation, and LinkedIn.


  The FeedBoss catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FeedBoss'' developer surface includes changelog, authentication, signup flow, documentation, pricing, engineering blog, getting-started guide, and 21 more developer resources.'
plans:
- name: FeedBoss Plans Pricing
  plan_count: 3
  slug: feedboss-ai-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: FeedBoss API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 4
  slug: feedboss-ai-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 43.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.1
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FeedBoss Authentication
  slug: feedboss-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FeedBoss Domain Security
  slug: feedboss-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FeedBoss Vulnerability Disclosure
  slug: feedboss-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: feedboss-ai
tags:
- Company
- Artificial Intelligence
- Marketing
- Content Automation
- LinkedIn
website: https://feedboss.ai/
---
