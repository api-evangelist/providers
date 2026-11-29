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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.7
  scored_at: '2026-11-28'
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
  slug: usecommune-articles-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'What Commune knows about one subscriber that a newsletter''s email provider cannot answer: engagement scored across the inbox and the community together, and the raw event stream those scores are summe'
  name: Commune Engagement API
  slug: usecommune-engagement-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: Where a newsletter's events go, and how a creator changes it. Commune hands every event it publishes to a delivery service that owns fan out, retries, signing and the delivery log, and a destination i
  name: Commune Event delivery API
  slug: usecommune-event-delivery-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: A highlight is a passage of an article a reader marked. It anchors a comment to the exact sentence that prompted it.
  name: Commune Highlights API
  slug: usecommune-highlights-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: A message is a reply inside a thread, up to two levels deep. Reactions hang off a message.
  name: Commune Messages API
  slug: usecommune-messages-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'The rolled up numbers for a newsletter and for one article: headline stats for a period, acquisition attribution, bucketed series for charting, and one article''s email performance beside its community'
  name: Commune Metrics API
  slug: usecommune-metrics-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: A newsletter is the top level object in Commune. It owns its articles, its chat, its subscribers and its team. Everything else in this API hangs off one.
  name: Commune Newsletters API
  slug: usecommune-newsletters-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'The API''s own machinery rather than any newsletter''s data: the readiness probe, what a credential has left of its rate limit budgets, what its newsletter''s plan allows, and the newsletter''s API keys. '
  name: Commune Platform API
  slug: usecommune-platform-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: One query across newsletters, articles, people and chat. Where a reader starts who does not yet have an identifier for any of them.
  name: Commune Search API
  slug: usecommune-search-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: The addresses a newsletter sends from, and the state of the DNS that has to be in place for them to work. The sending half of the pair; Website domains is the other. Needs `sending`.
  name: Commune Senders API
  slug: usecommune-senders-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'A send is one dispatch of one article to a newsletter''s list: when it started, when it finished, and the three numbers it finished on. Not to be confused with Senders, one heading below: a sender is t'
  name: Commune Sends API
  slug: usecommune-sends-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: A tag segments a newsletter's audience. Sending an article to a tag stamps that article with an audience, which is what makes it invisible to everyone outside it. Named for the subscribers it is appli
  name: Commune Subscriber tags API
  slug: usecommune-subscriber-tags-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'Who receives a newsletter. Needs `audience`, and never a public surface: a newsletter''s list belongs to its creator. `GET /subscriptions` is that edge read from the other end, the lists one account is'
  name: Commune Subscribers API
  slug: usecommune-subscribers-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'Who may act on behalf of a newsletter: its owner, plus the members the owner added as admins, editors or guests. Both sides of that edge are here. A newsletter''s roster answers "who is on this team" a'
  name: Commune Team API
  slug: usecommune-team-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'A thread is a conversation inside a newsletter''s community. Commune has no separate posts or comments stack: a creator''s broadcast, a reader''s question and the discussion under an article are all thre'
  name: Commune Threads API
  slug: usecommune-threads-api
- baseURL: https://api.usecommune.com
  baseurl_source: declared
  description: 'A person with a Commune account: the readers who join a community and the writers who are credited on an article. Looked up by identifier or by username, and only ever as a public profile: never an em'
  name: Commune Users API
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
  title: ''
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
random_paper: 23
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
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 20.4
      score: 35.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.34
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
    contract_quality: 78.0
    developer_ergonomics: 56.5
    discoverability: 85.0
    operational_transparency: 59.5
  previous_composite: 67.3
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
    score: 35.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: usecommune-consume-events
  slug: usecommune-consume-events
- name: usecommune-newsletter-pulse
  slug: usecommune-newsletter-pulse
- name: usecommune-publish-an-article
  slug: usecommune-publish-an-article
- name: usecommune-segment-subscribers
  slug: usecommune-segment-subscribers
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
