---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: most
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
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: OpenWeb Agentic Access
  operation_count: 24
  slug: openweb-agentic-access
  summary_line: 24 operations · 10 acting
api_count: 9
apis:
- description: 'JWT-authenticated REST API for publishers on the OpenWeb platform: request an API token, export comments/users/ranks (v2 and v4), retrieve top comments and trending articles, manage SSO users (registe'
  name: OpenWeb Publisher API
  slug: openweb-publisher-api
- baseURL: https://api-exporter.openweb.com
  baseurl_source: contract
  description: The Export API from OpenWeb — 8 operation(s) for export.
  name: OpenWeb Export API
  phrasing_intents:
  - id: postV2ExportComments
    intent: Request a comment export (v2)
    question: How do I export comments from a date range using the v2 export API?
  - id: getV2ExportCommentsAbort
    intent: Abort a comment export (v2)
    question: How do I cancel a comment export request with the v2 API?
  - id: getV2ExportCommentsList
    intent: List finished comment exports (v2)
    question: Which comment exports have finished according to the v2 API?
  - id: getV2ExportCommentsStatus
    intent: Check a comment export status (v2)
    question: Is my comment export finished yet according to the v2 API?
  - id: postV4Export
    intent: Request a comments, users and ranks export (v4)
    question: How do I export comments, users and ranks for a conversation by date range?
  - id: getV4ExportAbort
    intent: Abort a comments, users and ranks export (v4)
    question: How do I cancel a v4 export of comments, users and ranks?
  - id: getV4ExportList
    intent: List finished comments, users and ranks exports (v4)
    question: Which v4 exports of comments, users and ranks have finished?
  - id: getV4ExportStatus
    intent: Check a comments, users and ranks export status (v4)
    question: Is my v4 export of comments, users and ranks finished?
  phrasing_ops: 8
  slug: openweb-export-api
- baseURL: https://api.openweb.com
  baseurl_source: declared
  description: Top Comments
  name: OpenWeb top comments API
  phrasing_intents:
  - id: getTopCommentsConversation
    intent: List top comments in a conversation
    question: What are the top comments on a specific conversation thread?
  - id: getTopCommentsSpot
    intent: List top comments for a spot
    question: Which comments are the most popular across a whole spot?
  - id: getTopCommentsUser
    intent: List top comments by a user
    question: What are the top comments written by a particular user?
  phrasing_ops: 3
  slug: openweb-top-comments-api
- baseURL: https://api.openweb.com
  baseurl_source: declared
  description: Trending Articles
  name: OpenWeb trending articles API
  phrasing_intents:
  - id: getTrendingArticles
    intent: List trending articles for a spot
    question: Which articles are trending on my spot right now?
  phrasing_ops: 1
  slug: openweb-trending-articles-api
- baseURL: https://seo.spot.im/v2
  baseurl_source: contract
  description: SEO related to an article
  name: OpenWeb Article API
  phrasing_intents:
  - id: post-article
    intent: Create SEO markup for an article
    question: How do I get Google to index my article with rich snippets?
  phrasing_ops: 1
  slug: openweb-article-api
- baseURL: https://seo.spot.im/v2
  baseurl_source: contract
  description: SEO related to a comment
  name: OpenWeb Comment API
  phrasing_intents:
  - id: post-comment
    intent: Get SEO markup for a comment
    question: How do I get the structured data Google uses to index a comment?
  phrasing_ops: 1
  slug: openweb-comment-api
- baseURL: https://seo.spot.im/v2
  baseurl_source: contract
  description: SEO related to a live blog
  name: OpenWeb live blog API
  phrasing_intents:
  - id: post-liveblog
    intent: Create SEO markup for a live blog
    question: How do I generate the SEO markup Google uses to index comments on a live blog?
  phrasing_ops: 1
  slug: openweb-live-blog-api
- baseURL: https://open-api.spot.im
  baseurl_source: contract
  description: Moderation Policy
  name: OpenWeb moderation policy API
  phrasing_intents:
  - id: get-conversation-policy-spot-spot_id-post-post_id
    intent: Get the moderation policy on an article
    question: What moderation policy is applied to a specific article?
  - id: post-conversation-policy-spot-spot_id-post-post_id-policy
    intent: Set the moderation policy on an article
    question: How do I change the comment rules on an article?
  phrasing_ops: 2
  slug: openweb-moderation-policy-api
- baseURL: https://seo.spot.im/v2
  baseurl_source: contract
  description: SEO related to scores and reviews
  name: OpenWeb score and reviews API
  phrasing_intents:
  - id: post-reviews
    intent: Create star and review markup for SEO
    question: How do I add star ratings and reviews to a page for SEO?
  phrasing_ops: 1
  slug: openweb-score-and-reviews-api
- baseURL: https://www.spot.im/api
  baseurl_source: contract
  description: SSO-related calls
  name: OpenWeb SSO API
  phrasing_intents:
  - id: getSsoV1RegisterUser
    intent: Register a user with SSO
    question: How do I register a new user with my own user ID and display name?
  - id: getSsoV1UpdateUser
    intent: Update an existing SSO user
    question: Can I change an existing user's email or bio through SSO?
  - id: postSsoV1User
    intent: Register a new user
    question: How do I register a brand-new user with their Spot ID?
  - id: getSsoV1UserByPrimaryKey
    intent: Get an SSO user's details
    question: What are the details of a user I registered with SSO?
  - id: deleteSsoV1UserByPrimaryKey
    intent: Delete an SSO user
    question: How do I delete a user's OpenWeb account for GDPR?
  phrasing_ops: 5
  slug: openweb-sso-api
- baseURL: https://api.openweb.com
  baseurl_source: declared
  description: Authorization token
  name: OpenWeb Token API
  phrasing_intents:
  - id: postV1PublisherAuth
    intent: Request an OpenWeb API token
    question: How do I get a JWT token to call the OpenWeb API?
  phrasing_ops: 1
  slug: openweb-token-api
artifact_total: 18
asyncapis:
- description: ''
  name: Openweb Notifications Webhooks
  slug: openweb-notifications-webhooks
common:
- group: other
  href: https://artifacts.apis.io/openweb/capabilities/openweb-capability-edges.yml
  title: OpenWeb Business Capability Map
  type: CapabilityMap
  url: capabilities/openweb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openweb/agentic-access/openweb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openweb-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openweb/rules/openweb-rules.yml
  title: ''
  type: Spectral
  url: rules/openweb-rules.yml
- group: design
  href: https://artifacts.apis.io/openweb/json-ld/openweb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openweb-context.jsonld
- group: design
  href: https://artifacts.apis.io/openweb/vocabulary/openweb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openweb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openweb/data-model/openweb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openweb-data-model.yml
- group: auth
  href: https://artifacts.apis.io/openweb/security/openweb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openweb-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/openweb/lifecycle/openweb-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/openweb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openweb/errors/openweb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openweb-problem-types.yml
- group: other
  href: https://artifacts.apis.io/openweb/hosts/openweb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openweb-hosts.yml
- group: other
  href: https://artifacts.apis.io/openweb/vendors/openweb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openweb-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openweb.com/de/privacy/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.openweb.com/feed/
- group: auth
  href: https://artifacts.apis.io/openweb/security/openweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openweb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openweb.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.openweb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.openweb.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.openweb.com/reference/post_v1-publisher-auth
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.openweb.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.openweb.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spotim
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openweb.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openweb.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.openweb.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.openweb.com
- group: build
  href: https://artifacts.apis.io/openweb/packages/openweb-packages.yml
  title: ''
  type: Packages
  url: packages/openweb-packages.yml
- group: build
  href: https://artifacts.apis.io/openweb/packages/openweb-packages.yml
  title: ''
  type: SDKs
  url: packages/openweb-packages.yml
- group: auth
  href: https://artifacts.apis.io/openweb/authentication/openweb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openweb-authentication.yml
- group: design
  href: https://artifacts.apis.io/openweb/conventions/openweb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openweb-conventions.yml
- group: design
  href: https://artifacts.apis.io/openweb/conformance/openweb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openweb-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.openweb.com
- group: design
  href: https://artifacts.apis.io/openweb/lifecycle/openweb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openweb-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/openweb/changelog/openweb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openweb-changelog.yml
- group: design
  href: https://artifacts.apis.io/openweb/asyncapi/openweb-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openweb-notifications-webhooks.yml
- group: design
  href: https://artifacts.apis.io/openweb/components/openweb-components.yml
  title: ''
  type: Components
  url: components/openweb-components.yml
- group: agent
  href: https://artifacts.apis.io/openweb/mcp/openweb-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/openweb-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openweb/well-known/openweb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openweb-well-known.yml
- group: agent
  href: https://artifacts.apis.io/openweb/llms/openweb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openweb-llms.txt
- group: commercial
  href: https://artifacts.apis.io/openweb/terms/openweb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openweb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openweb/privacy/openweb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openweb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openweb/compliance/openweb-compliance.yml
  title: ''
  type: Attestations
  url: compliance/openweb-compliance.yml
- group: other
  href: https://artifacts.apis.io/openweb/eligibility/openweb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openweb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openweb/ai-preferences/openweb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openweb-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openweb/data-license/openweb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openweb-data-license.yml
created: '2026-07-17'
description: OpenWeb (formerly Spot.IM) is a community and audience-engagement platform for publishers, delivering OpenWebOS — a unified, end-to-end suite for building community, harnessing first-party data, and driving sustainable revenue. Its developer platform exposes a JWT-authenticated Publisher API (comment export, top comments, trending articles, SSO user management, moderation policy, and SEO markup services) at api.openweb.com, a notification webhook surface, and web, Android, iOS, and React Native SDKs for embedding Conversation, Reactions, Community Spotlight, Live Blog, and Standalone Ad experiences. Backed by Insight Partners.
image: https://www.openweb.com/wp-content/uploads/2025/09/favicon-32x32-1.png
jsonld:
- class_count: 5
  name: Openweb Context
  property_count: 7
  slug: openweb-context
layout: provider
modified: '2026-10-06'
name: OpenWeb
nav: Providers
network: true
overview: 'OpenWeb publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Export API, top comments API, trending articles API, and 8 more. Tagged areas include Company, Consumer, Community, Comments, and Audience Engagement.


  The OpenWeb catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OpenWeb''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, authentication, and 38 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: OpenWeb API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: openweb-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.42
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 61.1
    developer_ergonomics: 39.5
    discoverability: 78.6
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openweb/openweb-2026-08-07T190658.png
security:
- kind: authentication
  name: OpenWeb Authentication
  slug: openweb-authentication
  summary_line: http/jwt/sso · 4 schemes
- kind: domain-security
  name: OpenWeb Domain Security
  slug: openweb-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: OpenWeb Trust Center
  slug: openweb-trust-center
  summary_line: SOC 2 Type II
slug: openweb
tags:
- Company
- Consumer
- Community
- Comments
- Audience Engagement
- Publishing
- Media
- Moderation
- Identity
- SSO
- Webhook
website: https://www.openweb.com/
---
