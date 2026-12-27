---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: veezee-io Agentic Access
  operation_count: 23
  slug: veezee-io-agentic-access
  summary_line: 23 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The Checkout API from veezee-io — 1 operation(s) for checkout.
  name: veezee-io Checkout API
  phrasing_intents:
  - id: createCheckout
    intent: Buy a credit pack and start checkout
    question: How do I buy a credit pack and get an API key?
  phrasing_ops: 1
  slug: veezee-io-checkout-api
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The Claim API from veezee-io — 1 operation(s) for claim.
  name: veezee-io Claim API
  phrasing_intents:
  - id: claim
    intent: Claim a trial account with a token
    question: How do I turn a trial claim link into a real account?
  phrasing_ops: 1
  slug: veezee-io-claim-api
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The Keys API from veezee-io — 1 operation(s) for keys.
  name: veezee-io Keys API
  phrasing_intents:
  - id: mintKey
    intent: Get a free trial API key
    question: How do I get a free trial API key without signing up?
  phrasing_ops: 1
  slug: veezee-io-keys-api
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The Portal API from veezee-io — 1 operation(s) for portal.
  name: veezee-io Portal API
  phrasing_intents:
  - id: createPortalSession
    intent: Open the billing portal
    question: How does a customer manage or cancel their subscription?
  phrasing_ops: 1
  slug: veezee-io-portal-api
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The Recover API from veezee-io — 1 operation(s) for recover.
  name: veezee-io Recover API
  phrasing_intents:
  - id: recover
    intent: Request a re-key link for a claimed account
    question: How do I get a new key for an account I claimed?
  phrasing_ops: 1
  slug: veezee-io-recover-api
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The Reddit API from veezee-io — 6 operation(s) for reddit.
  name: veezee-io Reddit API
  phrasing_intents:
  - id: redditSearch
    intent: Search Reddit posts, comments, subreddits or users
    question: What are people saying on Reddit about a product or problem?
  - id: getSubreddit
    intent: Get a subreddit's profile
    question: How many subscribers and active users does a subreddit have?
  - id: getSubredditPosts
    intent: Get a subreddit's posts
    question: What are the latest posts in a subreddit?
  - id: getRedditUser
    intent: Get a Reddit user's profile
    question: How old is a Reddit user and how much karma do they have?
  - id: getRedditPost
    intent: Get Reddit posts by id
    question: How do I fetch the full text of Reddit posts from their ids?
  - id: redditResolveUrl
    intent: Identify a Reddit URL
    question: Does this Reddit link point to a post, comment, subreddit or user?
  phrasing_ops: 6
  slug: veezee-io-reddit-api
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The Rekey API from veezee-io — 1 operation(s) for rekey.
  name: veezee-io Rekey API
  phrasing_intents:
  - id: rekey
    intent: Issue a new API key from a recovery token
    question: How do I get a new API key after losing access to my account?
  phrasing_ops: 1
  slug: veezee-io-rekey-api
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The Usage API from veezee-io — 1 operation(s) for usage.
  name: veezee-io Usage API
  phrasing_intents:
  - id: getUsage
    intent: Check my credit balance and recent charges
    question: How many credits do I have left and what did I spend them on?
  phrasing_ops: 1
  slug: veezee-io-usage-api
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The X API from veezee-io — 5 operation(s) for x.
  name: veezee-io X API
  phrasing_intents:
  - id: xSearch
    intent: Search X (formerly Twitter)
    question: How do I search X for a keyword and get the most popular tweets?
  - id: getXProfile
    intent: Get an X profile
    question: How do I get the bio, follower count and verification status of an X account?
  - id: getXTweets
    intent: Get an X account's tweets
    question: How do I read the tweets from an X account?
  - id: getXTweet
    intent: Get one X tweet with full metrics
    question: How do I see the full engagement metrics for a single X tweet?
  - id: xResolveUrl
    intent: Identify an X URL
    question: How do I find out whether an X link points at a profile or a tweet?
  phrasing_ops: 5
  slug: veezee-io-x-api
- baseURL: https://api.veezee.io
  baseurl_source: declared
  description: The Linked In API from veezee-io — 5 operation(s) for linked in.
  name: veezee-io Linked In API
  phrasing_intents:
  - id: resolveUrl
    intent: Identify what a LinkedIn URL points to
    question: Does this LinkedIn profile URL resolve to a person, company or post?
  - id: getProfile
    intent: Get a person's LinkedIn profile
    question: How do I fetch one person's full LinkedIn profile?
  - id: searchPeople
    intent: Search people on LinkedIn
    question: Who works at a given company in a certain role?
  - id: getCompany
    intent: Get a company's LinkedIn page
    question: How do I get a company's description and employee count?
  - id: getPosts
    intent: Get recent posts by a person or company
    question: What recent posts has a company posted?
  phrasing_ops: 5
  slug: veezee-io-linked-in-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/veezee-io/capabilities/veezee-io-capability-edges.yml
  title: veezee-io Business Capability Map
  type: CapabilityMap
  url: capabilities/veezee-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/veezee-io/agentic-access/veezee-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veezee-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/veezee-io/rate-limits/veezee-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veezee-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veezee-io/plans/veezee-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veezee-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veezee-io/rules/veezee-io-rules.yml
  title: ''
  type: Spectral
  url: rules/veezee-io-rules.yml
- group: design
  href: https://artifacts.apis.io/veezee-io/json-ld/veezee-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/veezee-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/veezee-io/vocabulary/veezee-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veezee-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/veezee-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/veezee-io/data-model/veezee-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veezee-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/veezee-io/cli/veezee-io-cli.yml
  title: ''
  type: CLI
  url: cli/veezee-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/veezee-io/changelog/veezee-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/veezee-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/veezee-io/conventions/veezee-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/veezee-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/veezee-io/conventions/veezee-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veezee-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/veezee-io/security/veezee-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/veezee-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veezee-io/authentication/veezee-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veezee-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/veezee-io/lifecycle/veezee-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/veezee-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veezee-io/errors/veezee-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veezee-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veezee-io/conformance/veezee-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veezee-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veezee-io/llms/veezee-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veezee-io-llms.txt
- group: other
  href: https://artifacts.apis.io/veezee-io/a2a/veezee-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/veezee-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/veezee-io/mcp/veezee-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/veezee-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/veezee-io/well-known/veezee-io-specification-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veezee-io-specification-security.txt
- group: auth
  href: https://artifacts.apis.io/veezee-io/well-known/veezee-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veezee-io-security.txt
- group: agent
  href: https://artifacts.apis.io/veezee-io/well-known/veezee-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veezee-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/veezee-io/hosts/veezee-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veezee-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/veezee-io/vendors/veezee-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veezee-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/veezee-io/packages/veezee-io-packages.yml
  title: ''
  type: Packages
  url: packages/veezee-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://veezee.io/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://veezee.io/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@veezee/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veezeehq
- group: operate
  title: ''
  type: ChangeLog
  url: https://veezee.io/changelog
- group: auth
  href: https://artifacts.apis.io/veezee-io/security/veezee-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veezee-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veezee-io/security/veezee-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veezee-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veezee.io/
- group: docs
  title: ''
  type: Documentation
  url: https://veezee.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://veezee.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://veezee.io/#quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://veezee.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veezee.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veezee.io/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://veezee.io/docs
- group: commercial
  href: https://artifacts.apis.io/veezee-io/terms/veezee-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/veezee-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/veezee-io/privacy/veezee-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/veezee-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/veezee-io/eligibility/veezee-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/veezee-io-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veezeehq/veezee-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veezeehq/veezee-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veezeehq/veezee-sdk
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://veezee.io/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://veezee.io/openapi.json
  - status: 401
    url: https://mcp.veezee.io/mcp
  - status: 200
    url: https://veezee.io/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: 'LinkedIn, Reddit, and X (formerly Twitter) data for AI agents: people search, profile enrichment, discussion search, and recency sweeps over MCP or REST. No signup: your agent mints its own free key in one call.'
finops:
- has_sources: true
  method: derived
  name: veezee-io Finops
  primary_unit: ''
  service_category: ''
  slug: veezee-io-finops
  template: true
image: https://veezee.io/og.png
json_schemas:
- name: person_envelope
  property_count: 9
  slug: veezee-io-person-envelope
- name: reddit_search_envelope
  property_count: 9
  slug: veezee-io-reddit-search-envelope
- name: reddit_thread_envelope
  property_count: 9
  slug: veezee-io-reddit-thread-envelope
- name: reddit_user_envelope
  property_count: 9
  slug: veezee-io-reddit-user-envelope
- name: usage_envelope
  property_count: 9
  slug: veezee-io-usage-envelope
- name: x_search_envelope
  property_count: 9
  slug: veezee-io-x-search-envelope
- name: x_tweet_envelope
  property_count: 9
  slug: veezee-io-x-tweet-envelope
jsonld:
- class_count: 16
  name: Veezee Io Context
  property_count: 20
  slug: veezee-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.veezee.io.
  name: veezee-io MCP Server
  slug: veezee-io-mcp-yml
modified: '2026-10-29'
name: veezee-io
nav: Providers
network: true
overview: 'veezee-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Checkout API, Claim API, Keys API, and 7 more. Tagged areas include Artificial Intelligence, Data, Data Enrichment, Social Media, and Search.


  The veezee-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  veezee-io''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 42 more developer resources.'
plans:
- name: veezee-io Plans Pricing
  plan_count: 4
  slug: veezee-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: veezee-io Rate Limits
  slug: veezee-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: veezee-io API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: veezee-io-rules
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.93
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 61.0
    discoverability: 85.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/veezee-io/veezee-io-2026-11-03T145636.png
security:
- kind: authentication
  name: veezee-io Authentication
  slug: veezee-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: veezee-io Domain Security
  slug: veezee-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: veezee-io Vulnerability Disclosure
  slug: veezee-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: mint-key
  slug: veezee-io-mintkey-skill
  url: https://artifacts.apis.io/veezee-io/skills/veezee-io-mintkey-skill.md
slug: veezee-io
tags:
- Artificial Intelligence
- Data
- Data Enrichment
- Social Media
- Search
website: https://veezee.io/
---
