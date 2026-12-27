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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Disqus Agentic Access
  operation_count: 25
  slug: disqus-agentic-access
  summary_line: 25 operations · 13 acting
api_count: 1
apis:
- baseURL: https://disqus.com/api/3.0/
  baseurl_source: declared
  description: The Categories API from Disqus — 2 operation(s) for categories.
  name: Disqus Categories API
  phrasing_intents:
  - id: categoriesList
    intent: List forum categories
    question: Which categories exist in my forum?
  - id: categoriesDetails
    intent: Get a forum category
    question: What are the details of a specific forum category?
  phrasing_ops: 2
  slug: disqus-categories-api
- baseURL: https://disqus.com/api/3.0/
  baseurl_source: declared
  description: The Forums API from Disqus — 10 operation(s) for forums.
  name: Disqus Forums API
  phrasing_intents:
  - id: forumsDetails
    intent: Get a forum's details
    question: What are the details of a forum, like its name and URL?
  - id: forumsCreate
    intent: Create a new forum
    question: How do I create a new forum on Disqus?
  - id: forumsUpdate
    intent: Update a forum's details
    question: Can I rename an existing forum or change its settings?
  - id: forumsListThreads
    intent: List threads in a forum
    question: What threads are posted in a forum?
  - id: forumsListPosts
    intent: List posts in a forum
    question: Which posts have been made in a forum?
  - id: forumsListModerators
    intent: List a forum's moderators
    question: Who are the moderators of a forum?
  - id: forumsAddModerator
    intent: Add a moderator to a forum
    question: How do I make someone a moderator of a forum?
  - id: forumsRemoveModerator
    intent: Remove a moderator from a forum
    question: Can I take away someone's moderator status on a forum?
  phrasing_ops: 10
  slug: disqus-forums-api
- baseURL: https://disqus.com/api/3.0/
  baseurl_source: declared
  description: The Posts API from Disqus — 6 operation(s) for posts.
  name: Disqus Posts API
  phrasing_intents:
  - id: postsDetails
    intent: Get a post's details
    question: How do I see the full details of one comment post?
  - id: postsCreate
    intent: Post a comment
    question: How do I post a new comment on a thread?
  - id: postsList
    intent: List posts in a forum
    question: Which comments have been posted in a forum?
  - id: postsApprove
    intent: Approve posts
    question: How do I approve pending comments?
  - id: postsRemove
    intent: Remove posts
    question: How do I delete a spam comment?
  - id: postsVote
    intent: Vote on a post
    question: How do I upvote a comment?
  phrasing_ops: 6
  slug: disqus-posts-api
- baseURL: https://disqus.com/api/3.0/
  baseurl_source: declared
  description: The Threads API from Disqus — 4 operation(s) for threads.
  name: Disqus Threads API
  phrasing_intents:
  - id: threadsDetails
    intent: Get a discussion thread's details
    question: What are the details of a particular discussion thread?
  - id: threadsCreate
    intent: Create a discussion thread
    question: How do I start a new discussion thread?
  - id: threadsList
    intent: List discussion threads
    question: Which discussion threads exist on my forum?
  - id: threadsListPosts
    intent: List posts in a discussion thread
    question: What comments are in a particular discussion thread?
  phrasing_ops: 4
  slug: disqus-threads-api
- baseURL: https://disqus.com/api/3.0/
  baseurl_source: declared
  description: The Users API from Disqus — 3 operation(s) for users.
  name: Disqus Users API
  phrasing_intents:
  - id: usersDetails
    intent: Get a user's profile details
    question: How do I look up a user's profile by their Disqus username?
  - id: usersFollow
    intent: Follow a user
    question: How do I follow another Disqus user?
  - id: usersUnfollow
    intent: Unfollow a user
    question: How do I stop following a user?
  phrasing_ops: 3
  slug: disqus-users-api
artifact_total: 21
collections:
- collection_type: open
  name: Disqus Public Categories API
  slug: open-disqus-categories-api
- collection_type: open
  name: Disqus Public Categories Forums API
  slug: open-disqus-forums-api
- collection_type: open
  name: Disqus Public Categories Posts API
  slug: open-disqus-posts-api
- collection_type: open
  name: Disqus Public Categories Threads API
  slug: open-disqus-threads-api
- collection_type: open
  name: Disqus Public Categories Users API
  slug: open-disqus-users-api
- collection_type: open
  name: Disqus Public API
  slug: open-disqus
common:
- group: commercial
  href: https://artifacts.apis.io/disqus/plans/disqus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/disqus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/disqus/rules/disqus-rules.yml
  title: ''
  type: Spectral
  url: rules/disqus-rules.yml
- group: design
  href: https://artifacts.apis.io/disqus/vocabulary/disqus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/disqus-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/disqus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/disqus/changelog/disqus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/disqus-changelog.yml
- group: design
  href: https://artifacts.apis.io/disqus/conventions/disqus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/disqus-conventions.yml
- group: design
  href: https://artifacts.apis.io/disqus/errors/disqus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/disqus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/disqus/conformance/disqus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disqus-conformance.yml
- group: other
  href: https://artifacts.apis.io/disqus/overlays/disqus-categories-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/disqus-categories-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/disqus/llms/disqus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/disqus-llms.txt
- group: auth
  href: https://artifacts.apis.io/disqus/well-known/disqus-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/disqus-help-security.txt
- group: agent
  href: https://artifacts.apis.io/disqus/well-known/disqus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/disqus-well-known.yml
- group: other
  href: https://artifacts.apis.io/disqus/hosts/disqus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/disqus-hosts.yml
- group: build
  href: https://artifacts.apis.io/disqus/integrations/disqus-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/disqus-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/disqus/vendors/disqus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/disqus-vendors.yml
- group: build
  href: https://artifacts.apis.io/disqus/packages/disqus-packages.yml
  title: ''
  type: SDKs
  url: packages/disqus-packages.yml
- group: build
  href: https://artifacts.apis.io/disqus/packages/disqus-packages.yml
  title: ''
  type: Packages
  url: packages/disqus-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.disqus.com/en/articles/1717056-publisher-quick-start-guide
- group: other
  href: https://artifacts.apis.io/disqus/capabilities/disqus-capability-edges.yml
  title: Disqus Business Capability Map
  type: X-CapabilityMap
  url: capabilities/disqus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/disqus/agentic-access/disqus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/disqus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/disqus/security/disqus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disqus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/disqus/authentication/disqus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/disqus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/disqus/scopes/disqus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/disqus-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://disqus.com
- group: docs
  title: ''
  type: Documentation
  url: https://disqus.com/api/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://disqus.com/api/applications/
- group: auth
  title: ''
  type: Authentication
  url: https://disqus.com/api/docs/auth/
- group: commercial
  title: ''
  type: Pricing
  url: https://disqus.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://disqus.com/profile/signup/
- group: start
  title: ''
  type: Login
  url: https://disqus.com/profile/login/
- group: operate
  title: ''
  type: Help
  url: https://help.disqus.com/
- group: operate
  title: ''
  type: Support
  url: https://help.disqus.com/en/articles/1717104-contacting-disqus
- group: company
  title: ''
  type: Blog
  url: https://blog.disqus.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.disqus.com/en/articles/1717103-disqus-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.disqus.com/en/articles/1717102-terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/disqus
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/disqus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/disqus
- group: commercial
  href: https://artifacts.apis.io/disqus/terms/disqus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/disqus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/disqus/privacy/disqus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/disqus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/disqus/eligibility/disqus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/disqus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/disqus/ai-preferences/disqus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/disqus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/disqus/data-license/disqus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/disqus-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: API documentation is HTML without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://disqus.com/api/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-11'
description: Disqus is on a mission to help publishers engage, grow, and monetize their audiences. It provides a hosted web comments and community discussion service that enables publishers and bloggers to add threaded commenting, social sharing, and audience engagement features without maintaining their own backend. The Disqus Public API allows developers to read and write comments, threads, forums, users, and category data, integrating Disqus communities into custom applications. Authentication uses OAuth 2.0 with an API key and secret, and all REST endpoints are served from disqus.com/api/3.0/. The platform supports extensive moderation tools, analytics, and customization options to foster vibrant online discussions.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/disqus.png
layout: provider
modified: '2026-05-11'
name: Disqus
nav: Providers
network: true
overview: 'Disqus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Categories API, Forums API, Posts API, and 2 more. Tagged areas include Comments, Community, Discussions, Publishing, and Audience Engagement.


  The Disqus catalog on APIs.io includes 1 Spectral governance ruleset.


  Disqus'' developer surface includes changelog, getting-started guide, authentication, documentation, pricing, signup flow, support, and 36 more developer resources.'
plans:
- name: Disqus Plans Pricing
  plan_count: 13
  slug: disqus-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Disqus API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: disqus-rules
scopes:
- name: Disqus Scopes
  scope_count: 3
  slug: disqus-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.28
  coverage:
    artifact_dirs: 35
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 46.7
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/disqus/disqus-2026-06-20T180049.png
security:
- kind: authentication
  name: Disqus Authentication
  slug: disqus-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Disqus Domain Security
  slug: disqus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: disqus-forums-manage-moderators
  slug: disqus-forums-manage-moderators
  url: https://artifacts.apis.io/disqus/skills/disqus-forums-manage-moderators.md
- name: disqus-manage-user-follow
  slug: disqus-manage-user-follow
  url: https://artifacts.apis.io/disqus/skills/disqus-manage-user-follow.md
- name: disqus-posts-create-approve-list
  slug: disqus-posts-create-approve-list
  url: https://artifacts.apis.io/disqus/skills/disqus-posts-create-approve-list.md
- name: disqus-threads-create-and-get-details
  slug: disqus-threads-create-and-get-details
  url: https://artifacts.apis.io/disqus/skills/disqus-threads-create-and-get-details.md
slug: disqus
tags:
- Comments
- Community
- Discussions
- Publishing
- Audience Engagement
- Social
website: https://disqus.com
---
