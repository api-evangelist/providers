---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: Commune Agentic Access
  operation_count: 63
  slug: usecommune-agentic-access
  summary_line: 63 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'An article is one thing a newsletter published: written in Commune and sent, or imported from the newsletter''s provider. Two rules gate every article read and are described on each operation. First, a'
  name: Commune Articles API
  phrasing_intents:
  - id: listNewsletterArticles
    intent: List a newsletter's articles
    question: What articles has a newsletter published?
  - id: createArticle
    intent: Write a new newsletter article
    question: How do I write a new article for a newsletter?
  - id: getArticle
    intent: Read an article's full content
    question: How do I read the full text of a newsletter article?
  - id: updateArticle
    intent: Edit an existing newsletter article
    question: How do I change the subject line or cover image of an article?
  - id: listArticleAuthors
    intent: List the authors credited on an article
    question: Who wrote a particular newsletter article?
  - id: createArticleImage
    intent: Store an image for an article
    question: How do I upload an image to an article?
  - id: sendArticleTest
    intent: Send a test copy of an article
    question: How do I preview an article before sending it to the list?
  - id: scheduleArticle
    intent: Schedule an article to go out later
    question: How do I queue an article to go out at a future time?
  phrasing_ops: 12
  slug: usecommune-articles-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'What Commune knows about one subscriber that a newsletter''s email provider cannot answer: engagement scored across the inbox and the community together, and the raw event stream those scores are summe'
  name: Commune Engagement API
  phrasing_intents:
  - id: listNewsletterInsights
    intent: Score subscribers' engagement in a newsletter
    question: How do I see which subscribers are engaged with my newsletter?
  - id: listNewsletterEvents
    intent: List a newsletter's engagement events
    question: What did readers actually do in my newsletter's community?
  phrasing_ops: 2
  slug: usecommune-engagement-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: Where a newsletter's events go, and how a creator changes it. Commune hands every event it publishes to a delivery service that owns fan out, retries, signing and the delivery log, and a destination i
  name: Commune Event delivery API
  phrasing_intents:
  - id: listNewsletterDestinations
    intent: List where a newsletter's events are delivered
    question: Which destinations are my newsletter's events delivered to?
  - id: listNewsletterDeliveryAttempts
    intent: List delivery attempts for a newsletter
    question: Did my endpoint receive each event my newsletter sent?
  - id: getDeliveryAttempt
    intent: Get one delivery attempt
    question: What happened when a specific event was delivered to a destination?
  - id: replayDeliveryAttempt
    intent: Redeliver an event to a destination
    question: Can I retry delivering an event to a destination that failed?
  - id: createPortalSession
    intent: Open the event delivery portal
    question: How do I add or edit a destination for my newsletter?
  phrasing_ops: 5
  slug: usecommune-event-delivery-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: A highlight is a passage of an article a reader marked. It anchors a comment to the exact sentence that prompted it.
  name: Commune Highlights API
  phrasing_intents:
  - id: listArticleHighlights
    intent: List the highlights readers made in an article
    question: Which passages did readers highlight in a particular article?
  - id: getHighlight
    intent: Retrieve one highlight
    question: How do I read a single highlighted passage from an article?
  phrasing_ops: 2
  slug: usecommune-highlights-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: A message is a reply inside a thread, up to two levels deep. Reactions hang off a message.
  name: Commune Messages API
  phrasing_intents:
  - id: listThreadMessages
    intent: List the replies in a thread
    question: What replies have been posted in a thread, oldest first?
  - id: getMessage
    intent: Read one message in a thread
    question: How do I read a single reply in a thread?
  phrasing_ops: 2
  slug: usecommune-messages-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'The rolled up numbers for a newsletter and for one article: headline stats for a period, acquisition attribution, bucketed series for charting, and one article''s email performance beside its community'
  name: Commune Metrics API
  phrasing_intents:
  - id: getNewsletterStats
    intent: Get headline numbers for a newsletter
    question: How did a newsletter's audience, publishing and email perform over a period?
  - id: getNewsletterGrowth
    intent: Break down a newsletter's subscriber growth
    question: Where did a newsletter's new subscribers come from?
  - id: getNewsletterTimeseries
    intent: Bucket a newsletter metric over time
    question: How has a newsletter's subscriber count changed day by day?
  - id: getArticleStats
    intent: Get an article's email and community performance
    question: How did one article perform in the email and in the community?
  phrasing_ops: 4
  slug: usecommune-metrics-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: A newsletter is the top level object in Commune. It owns its articles, its chat, its subscribers and its team. Everything else in this API hangs off one.
  name: Commune Newsletters API
  phrasing_intents:
  - id: listNewsletters
    intent: List newsletters my credential reaches
    question: Which newsletters does my credential have access to?
  - id: getNewsletter
    intent: Get a newsletter by handle
    question: What does a newsletter look like, and who writes it?
  phrasing_ops: 2
  slug: usecommune-newsletters-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'The API''s own machinery rather than any newsletter''s data: the readiness probe, what a credential has left of its rate limit budgets, what its newsletter''s plan allows, and the newsletter''s API keys. '
  name: Commune Platform API
  phrasing_intents:
  - id: getStatus
    intent: Check the API service status
    question: Is the API up and routing right now?
  - id: getRateLimit
    intent: Check my rate limit state
    question: How many requests do I have left on each budget?
  - id: getNewsletterEntitlements
    intent: See what I'm allowed to do with a newsletter
    question: What can my credential do with this newsletter?
  - id: listNewsletterApiKeys
    intent: List a newsletter's API keys
    question: Which API keys can reach this newsletter?
  - id: getApiKey
    intent: Retrieve an API key
    question: What does one API key look like?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I stop a credential from working?
  phrasing_ops: 6
  slug: usecommune-platform-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: One query across newsletters, articles, people and chat. Where a reader starts who does not yet have an identifier for any of them.
  name: Commune Search API
  phrasing_intents:
  - id: search
    intent: Search newsletters, articles and chat
    question: How do I search the newsletters and articles my credential can see?
  phrasing_ops: 1
  slug: usecommune-search-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: The addresses a newsletter sends from, and the state of the DNS that has to be in place for them to work. The sending half of the pair; Website domains is the other. Needs `sending`.
  name: Commune Senders API
  phrasing_intents:
  - id: listNewsletterSenders
    intent: List a newsletter's sending addresses
    question: Which email addresses can a newsletter send from?
  - id: getSender
    intent: Get a sending address
    question: What DNS records does a sender need to verify?
  phrasing_ops: 2
  slug: usecommune-senders-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'A send is one dispatch of one article to a newsletter''s list: when it started, when it finished, and the three numbers it finished on. Not to be confused with Senders, one heading below: a sender is t'
  name: Commune Sends API
  phrasing_intents:
  - id: listNewsletterSends
    intent: List a newsletter's dispatches
    question: How do I see every run a newsletter has been sent out?
  - id: getSend
    intent: Retrieve a newsletter send
    question: How do I look up one send by its ID?
  phrasing_ops: 2
  slug: usecommune-sends-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: A tag segments a newsletter's audience. Sending an article to a tag stamps that article with an audience, which is what makes it invisible to everyone outside it. Named for the subscribers it is appli
  name: Commune Subscriber tags API
  phrasing_intents:
  - id: listNewsletterTags
    intent: List a newsletter's audience tags
    question: Which tags are used to segment my newsletter's audience?
  - id: createTag
    intent: Create a newsletter audience tag
    question: How do I create a new segment of my newsletter's audience?
  - id: getTag
    intent: Retrieve a tag
    question: What name and status does a particular tag have?
  - id: updateTag
    intent: Rename an audience tag
    question: Can I rename a tag that an article was addressed to?
  - id: deleteTag
    intent: Retire or delete a tag
    question: How do I retire a tag that articles were sent to?
  - id: addTagSubscribers
    intent: Apply a tag to many subscribers
    question: How do I add a list of subscribers to a tag in one request?
  - id: addSubscriberTag
    intent: Apply a tag to one subscriber
    question: How does a single subscriber gain access to articles addressed to a tag?
  - id: removeSubscriberTag
    intent: Take a tag off a subscriber
    question: How do I revoke a subscriber's access to articles addressed to a tag?
  phrasing_ops: 8
  slug: usecommune-subscriber-tags-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'Who receives a newsletter. Needs `audience`, and never a public surface: a newsletter''s list belongs to its creator. `GET /subscriptions` is that edge read from the other end, the lists one account is'
  name: Commune Subscribers API
  phrasing_intents:
  - id: listNewsletterSubscribers
    intent: List a newsletter's subscribers
    question: Who is subscribed to my newsletter?
  - id: getSubscriber
    intent: Retrieve a subscriber
    question: How do I look up one subscriber's details?
  - id: listSubscriptions
    intent: List newsletters a user subscribes to
    question: Which newsletters is this account subscribed to?
  - id: listNewsletterCommunity
    intent: List a newsletter's community members
    question: Who are the people in my newsletter's community?
  phrasing_ops: 4
  slug: usecommune-subscribers-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'Who may act on behalf of a newsletter: its owner, plus the members the owner added as admins, editors or guests. Both sides of that edge are here. A newsletter''s roster answers "who is on this team" a'
  name: Commune Team API
  phrasing_intents:
  - id: listNewsletterMembers
    intent: List a newsletter's team members
    question: Who is on a newsletter's team, oldest first?
  - id: listMemberships
    intent: List newsletters I am a member of
    question: Which newsletters is my account a member of?
  phrasing_ops: 2
  slug: usecommune-team-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'A thread is a conversation inside a newsletter''s community. Commune has no separate posts or comments stack: a creator''s broadcast, a reader''s question and the discussion under an article are all thre'
  name: Commune Threads API
  phrasing_intents:
  - id: listNewsletterThreads
    intent: List a newsletter's community threads
    question: What conversations are happening in a newsletter's community?
  - id: createThread
    intent: Start a community thread in a newsletter
    question: How do I start a new conversation in a newsletter's community?
  - id: getThread
    intent: Read a community thread
    question: What is the opening message of a community thread?
  - id: publishThread
    intent: Put a thread on the global feed
    question: How do I promote a newsletter thread to the global feed?
  - id: createMessage
    intent: Reply in a community thread
    question: How do I reply to a conversation in a newsletter's community?
  phrasing_ops: 5
  slug: usecommune-threads-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'A person with a Commune account: the readers who join a community and the writers who are credited on an article. Looked up by identifier or by username, and only ever as a public profile: never an em'
  name: Commune Users API
  phrasing_intents:
  - id: getMe
    intent: Get my own account profile
    question: Which account does this credential belong to?
  - id: getUser
    intent: Get a public user profile
    question: How do I read someone's public profile by username?
  phrasing_ops: 2
  slug: usecommune-users-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: The events Commune pushes to a consumer, rather than the resources a consumer pulls. Commune publishes state changes on 23 topics, each delivered as one HTTPS POST to an endpoint the consumer register
  name: Commune Webhooks API
  slug: usecommune-webhooks-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: A creator's own domain pointed at their Commune site, so their community lives at their address rather than at ours. The same prove you own this hostname flow as Senders, pointed at the site rather th
  name: Commune Website domains API
  phrasing_intents:
  - id: listNewsletterDomains
    intent: List a newsletter's website domains
    question: Which domains point at my newsletter's site?
  - id: getDomain
    intent: Get a website domain's records and reachability
    question: What DNS records does Commune publish for a domain?
  phrasing_ops: 2
  slug: usecommune-website-domains-api
artifact_total: 42
asyncapis:
- description: ''
  name: Usecommune Webhooks
  slug: usecommune-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/usecommune/finops/usecommune-finops.yml
  title: ''
  type: FinOps
  url: finops/usecommune-finops.yml
- group: auth
  href: https://artifacts.apis.io/usecommune/well-known/usecommune-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usecommune-security.txt
- group: auth
  href: https://artifacts.apis.io/usecommune/well-known/usecommune-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usecommune-api-security.txt
- group: other
  href: https://artifacts.apis.io/usecommune/capabilities/usecommune-capability-edges.yml
  title: Commune Business Capability Map
  type: CapabilityMap
  url: capabilities/usecommune-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usecommune/mcp/usecommune-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usecommune-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usecommune/llms/usecommune-api-reference-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usecommune-api-reference-llms.txt
- group: agent
  href: https://artifacts.apis.io/usecommune/agentic-access/usecommune-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usecommune-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/usecommune/rate-limits/usecommune-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usecommune-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usecommune/plans/usecommune-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usecommune-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usecommune/rules/usecommune-rules.yml
  title: ''
  type: Spectral
  url: rules/usecommune-rules.yml
- group: design
  href: https://artifacts.apis.io/usecommune/json-ld/usecommune-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usecommune-context.jsonld
- group: design
  href: https://artifacts.apis.io/usecommune/vocabulary/usecommune-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usecommune-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usecommune/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usecommune/asyncapi/usecommune-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/usecommune-webhooks.yml
- group: design
  href: https://artifacts.apis.io/usecommune/data-model/usecommune-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usecommune-data-model.yml
- group: operate
  href: https://artifacts.apis.io/usecommune/changelog/usecommune-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usecommune-changelog.yml
- group: design
  href: https://artifacts.apis.io/usecommune/conventions/usecommune-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usecommune-conventions.yml
- group: design
  href: https://artifacts.apis.io/usecommune/conventions/usecommune-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usecommune-conventions.yml
- group: design
  href: https://artifacts.apis.io/usecommune/lifecycle/usecommune-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usecommune-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usecommune/errors/usecommune-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usecommune-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usecommune/conformance/usecommune-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usecommune-conformance.yml
- group: other
  href: https://artifacts.apis.io/usecommune/overlays/usecommune-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usecommune-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/usecommune/llms/usecommune-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usecommune-llms.txt
- group: agent
  href: https://artifacts.apis.io/usecommune/llms/usecommune-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usecommune-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/usecommune/well-known/usecommune-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usecommune-well-known.yml
- group: other
  href: https://artifacts.apis.io/usecommune/hosts/usecommune-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usecommune-hosts.yml
- group: other
  href: https://artifacts.apis.io/usecommune/vendors/usecommune-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usecommune-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usecommune/authentication/usecommune-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usecommune-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usecommune/scopes/usecommune-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usecommune-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://usecommune.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usecommune.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://usecommune.dev/guides
- group: docs
  title: ''
  type: APIReference
  url: https://api-reference.usecommune.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://usecommune.dev/guides/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://api-reference.usecommune.dev/changes
- group: commercial
  title: ''
  type: Pricing
  url: https://usecommune.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://usecommune.com/register
- group: start
  title: ''
  type: Login
  url: https://usecommune.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usecommune.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usecommune.com/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/P6FtchV5e
- group: auth
  href: https://artifacts.apis.io/usecommune/security/usecommune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usecommune-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/usecommune/terms/usecommune-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usecommune-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usecommune/privacy/usecommune-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usecommune-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usecommune/eligibility/usecommune-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usecommune-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/usecommune/ai-preferences/usecommune-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/usecommune-ai-preferences.yml
created: '2026-10-07'
description: 'Commune turns newsletters into communities: each newsletter has an archive of articles and every article carries a threaded chat, with engagement insights, subscriber analytics, growth tracking and superfan identification on top. The Commune API (63 operations, 23 webhook topics, contract version 2026-08-26) exposes newsletters, articles, threads, messages, subscribers, tags, senders, domains, metrics, sends and event delivery over a cursor-paginated REST surface at api.usecommune.com, authenticated with bearer API keys or OAuth 2.1 (PKCE, dynamic client registration, RFC 9728 protected-resource metadata), versioned by a Commune-Version date header, with a required Idempotency-Key on every write and a hosted MCP server at api.usecommune.com/mcp.'
finops:
- has_sources: true
  method: derived
  name: Commune Finops
  primary_unit: subscription
  service_category: ''
  slug: usecommune-finops
  template: false
image: https://usecommune.com/favicon.ico
json_schemas:
- name: ApiKey
  property_count: 15
  slug: usecommune-api-key
- name: ArticlePerformance
  property_count: 4
  slug: usecommune-article-performance
- name: Article
  property_count: 18
  slug: usecommune-article
- name: DeliveryAttempt
  property_count: 13
  slug: usecommune-delivery-attempt
- name: Me
  property_count: 8
  slug: usecommune-me
- name: NewsletterStats
  property_count: 8
  slug: usecommune-newsletter-stats
- name: Send
  property_count: 10
  slug: usecommune-send
- name: User
  property_count: 5
  slug: usecommune-user
jsonld:
- class_count: 107
  name: Usecommune Context
  property_count: 243
  slug: usecommune-context
layout: provider
mcp_servers:
- description: Commune ships a hosted, remote MCP server at https://api.usecommune.com/mcp (Streamable HTTP). The guide describes job-shaped tools (for example 'which readers am I about to lose', draft/test/schedule
  name: Commune MCP Server
  slug: commune
modified: '2026-10-07'
name: Commune
nav: Providers
network: true
overview: 'Commune publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Articles API, Engagement API, Event delivery API, and 15 more. Tagged areas include Newsletters, Email, Community, Publishing, and Creator Economy.


  The Commune catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Commune''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Commune Plans Pricing
  plan_count: 3
  slug: usecommune-plans-pricing
- name: Commune Price Estimates
  plan_count: 0
  slug: usecommune-price-estimates
random_paper: 9
rate_limits:
- limit_count: 5
  name: Commune Rate Limits
  slug: usecommune-rate-limits
rules:
- authorship: generated
  effective_rule_count: 120
  extends:
  - spectral:oas
  name: Commune API Rules
  rule_count: 79
  severity_counts:
    error: 66
    hint: 0
    info: 2
    warn: 11
  slug: usecommune-rules
scopes:
- name: Commune Scopes
  scope_count: 14
  slug: usecommune-scopes
  summary_line: 14 scopes · authorizationCode
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.4
      facet: regulatory
      mean: 20.4
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.31
  coverage:
    artifact_dirs: 41
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 59.5
  previous_composite: 66.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/usecommune/usecommune-2026-10-11T131538.png
security:
- kind: authentication
  name: Commune Authentication
  slug: usecommune-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Commune Domain Security
  slug: usecommune-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: usecommune-consume-events
  slug: usecommune-consume-events
  url: https://artifacts.apis.io/usecommune/skills/usecommune-consume-events.md
- name: usecommune-newsletter-pulse
  slug: usecommune-newsletter-pulse
  url: https://artifacts.apis.io/usecommune/skills/usecommune-newsletter-pulse.md
- name: usecommune-publish-an-article
  slug: usecommune-publish-an-article
  url: https://artifacts.apis.io/usecommune/skills/usecommune-publish-an-article.md
- name: usecommune-segment-subscribers
  slug: usecommune-segment-subscribers
  url: https://artifacts.apis.io/usecommune/skills/usecommune-segment-subscribers.md
slug: usecommune
tags:
- Newsletters
- Email
- Community
- Publishing
- Creator Economy
- Subscribers
- Webhook
- MCP
- Analytics
- Content
website: https://usecommune.com
---
