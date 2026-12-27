---
access_model:
  confidence: high
  label: Free tier with self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://docs.paragraph.com/account/plans-and-credits
  - https://paragraph.com/pricing
  - plans/paragraph-plans-pricing.yml
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Paragraph Agentic Access
  operation_count: 45
  slug: paragraph-agentic-access
  summary_line: 45 operations · 14 acting
api_count: 1
apis:
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  description: The analytics API from Paragraph — 2 operation(s) for analytics.
  name: Paragraph Analytics API
  phrasing_intents:
  - id: analyticsQuery
    intent: Run a SQL query against analytics
    question: How do I count my posts by month with a custom analytics query?
  - id: analyticsSchema
    intent: Describe the analytics schema
    question: Which tables and columns does the analytics schema expose?
  phrasing_ops: 2
  slug: paragraph-analytics-api
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  description: The auth API from Paragraph — 2 operation(s) for auth.
  name: Paragraph Auth API
  phrasing_intents:
  - id: createAuthSession
    intent: Start an API auth session
    question: How do I get an API key for my CLI by approving a session in the browser?
  - id: getAuthSession
    intent: Get the API key from an auth session
    question: How do I get the API key once my browser session is approved?
  - id: deleteAuthSession
    intent: Deny a pending API auth session
    question: Can I cancel an API auth session before it is approved?
  phrasing_ops: 3
  slug: paragraph-auth-api
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: Operations related to tokenized content
  name: Paragraph Coins API
  phrasing_intents:
  - id: getCoin
    intent: Get a tokenized post by ID
    question: How do I look up a coined post by its internal ID?
  - id: getCoinByContract
    intent: Get a tokenized post by contract address
    question: Can I look up a coined post using its contract address?
  - id: getCoinHoldersById
    intent: List holders of a coined post by ID
    question: Who owns a tokenized post by its internal ID?
  - id: getCoinHoldersByContract
    intent: List holders of a coined post by contract address
    question: Which wallets hold a tokenized post by its contract address?
  - id: getBuyArgsById
    intent: Get buy arguments for a coined post by ID
    question: What does a wallet need to buy a tokenized post by its internal ID?
  - id: getBuyArgsByContract
    intent: Get buy arguments for a coin
    question: What does a wallet need to buy a token by its contract?
  - id: getSellArgsById
    intent: Get sell arguments for a coin
    question: How do I sell a coin I hold using its ID?
  - id: getSellArgsByContract
    intent: Get the args to sell a coin by contract address
    question: What do I need to sell a coin from my wallet when I only know its contract address?
  phrasing_ops: 11
  slug: paragraph-coins-api
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  description: The discover API from Paragraph — 3 operation(s) for discover.
  name: Paragraph Discover API
  phrasing_intents:
  - id: searchPosts
    intent: Search posts across publications
    question: How do I find posts about a given topic across all Paragraph publications?
  - id: searchBlogs
    intent: Search publications
    question: How do I find a publication by its name or slug?
  - id: searchCoins
    intent: Search writer coins
    question: How do I find a writer coin by its ticker or contract address?
  phrasing_ops: 3
  slug: paragraph-discover-api
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  description: The emails API from Paragraph — 1 operation(s) for emails.
  name: Paragraph Emails API
  phrasing_intents:
  - id: sendCustomEmail
    intent: Send a custom email to a list
    question: How do I email a list of subscribers from my publication?
  phrasing_ops: 1
  slug: paragraph-emails-api
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  description: The me API from Paragraph — 1 operation(s) for me.
  name: Paragraph Me API
  phrasing_intents:
  - id: getMe
    intent: Get my authenticated publication
    question: Which Paragraph publication does my API key belong to?
  phrasing_ops: 1
  slug: paragraph-me-api
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  conformant_ops: 2
  description: Operations related to posts and content
  name: Paragraph Posts API
  phrasing_intents:
  - id: getPostsFeed
    intent: Get the curated posts feed
    question: How do I get the latest posts from Paragraph's curated feed?
  - id: getPostsByTag
    intent: List posts tagged with a keyword
    question: How do I find all posts tagged with a specific keyword?
  - id: getPosts
    intent: List published posts in a publication
    question: How do I list only the published posts from one publication?
  - id: getPostById
    intent: Get a single post by ID
    question: How do I fetch the full details of one post?
  - id: updatePost
    intent: Update a post by its ID
    question: How do I edit the content of a post I already published?
  - id: deletePost
    intent: Delete a post by its ID
    question: How do I permanently delete a post from my publication?
  - id: getPostByPublicationIdAndPostSlug
    intent: Get a post by publication ID and slug
    question: How do I fetch a post using its slug and the publication's ID?
  - id: getPostByPublicationSlugAndPostSlug
    intent: Get a post by its publication and post slugs
    question: How do I load a post when I know both its publication slug and post slug?
  phrasing_ops: 13
  slug: paragraph-posts-api
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: Operations related to publications
  name: Paragraph Publications API
  phrasing_intents:
  - id: getPublicationById
    intent: Get a publication by ID
    question: How do I fetch a publication's details from its ID?
  - id: updatePublication
    intent: Update a publication's settings
    question: How do I change my publication's theme color or fonts?
  - id: getPublicationBySlug
    intent: Get a publication by slug
    question: How do I find a publication from its URL slug?
  - id: getPublicationByDomain
    intent: Get a publication by custom domain
    question: How do I find a publication from its custom domain?
  - id: getSubscriberCount
    intent: Get a publication's subscriber count
    question: How many subscribers does my publication have?
  phrasing_ops: 5
  slug: paragraph-publications-api
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  description: Operations related to subscriber management (requires API key)
  name: Paragraph Subscribers API
  phrasing_intents:
  - id: importSubscribers
    intent: Import subscribers from a CSV file
    question: How do I bulk add subscribers to my publication from a CSV?
  - id: addSubscriber
    intent: Add a subscriber
    question: How do I add a new subscriber to my publication?
  - id: removeSubscriber
    intent: Remove a subscriber
    question: How do I remove a subscriber from my publication?
  - id: listSubscribers
    intent: List subscribers
    question: Who are my active subscribers?
  phrasing_ops: 4
  slug: paragraph-subscribers-api
- baseURL: https://public.api.paragraph.com/api
  baseurl_source: declared
  description: Operations related to users and authors
  name: Paragraph Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user by ID
    question: How do I look up a Paragraph user's profile by their user ID?
  - id: getUserByWallet
    intent: Get a user by wallet address
    question: How do I find a Paragraph user's profile from their Ethereum wallet address?
  phrasing_ops: 2
  slug: paragraph-users-api
artifact_total: 32
collections:
- collection_type: open
  name: Paragraph analytics API
  slug: open-paragraph-analytics-api
- collection_type: open
  name: Paragraph analytics auth API
  slug: open-paragraph-auth-api
- collection_type: open
  name: Paragraph analytics coins API
  slug: open-paragraph-coins-api
- collection_type: open
  name: Paragraph analytics discover API
  slug: open-paragraph-discover-api
- collection_type: open
  name: Paragraph analytics emails API
  slug: open-paragraph-emails-api
- collection_type: open
  name: Paragraph analytics me API
  slug: open-paragraph-me-api
- collection_type: open
  name: Paragraph analytics posts API
  slug: open-paragraph-posts-api
- collection_type: open
  name: Paragraph analytics publications API
  slug: open-paragraph-publications-api
- collection_type: open
  name: Paragraph analytics subscribers API
  slug: open-paragraph-subscribers-api
- collection_type: open
  name: Paragraph analytics users API
  slug: open-paragraph-users-api
common:
- group: other
  href: https://artifacts.apis.io/paragraph/capabilities/paragraph-capability-edges.yml
  title: Paragraph Business Capability Map
  type: CapabilityMap
  url: capabilities/paragraph-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paragraph.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paragraph.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paragraph.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paragraph.com/getting-started/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paragraph-xyz
- group: company
  title: ''
  type: Blog
  url: https://paragraph.com/@blog
- group: operate
  title: ''
  type: Support
  url: https://docs.paragraph.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://paragraph.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.paragraph.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paragraph.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paragraph.com/privacy
- group: docs
  href: https://artifacts.apis.io/paragraph/openapi/_original/paragraph-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/paragraph-openapi-original.json
- group: other
  href: https://artifacts.apis.io/paragraph/overlays/paragraph-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paragraph-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/paragraph/authentication/paragraph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paragraph-authentication.yml
- group: build
  href: https://artifacts.apis.io/paragraph/packages/paragraph-packages.yml
  title: ''
  type: Packages
  url: packages/paragraph-packages.yml
- group: build
  href: https://artifacts.apis.io/paragraph/packages/paragraph-packages.yml
  title: ''
  type: SDKs
  url: packages/paragraph-packages.yml
- group: build
  href: https://artifacts.apis.io/paragraph/cli/paragraph-cli.yml
  title: ''
  type: CLI
  url: cli/paragraph-cli.yml
- group: agent
  href: https://artifacts.apis.io/paragraph/mcp/paragraph-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paragraph-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paragraph/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/paragraph/llms/paragraph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paragraph-llms.txt
- group: agent
  href: https://artifacts.apis.io/paragraph/well-known/paragraph-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paragraph-well-known.yml
- group: design
  href: https://artifacts.apis.io/paragraph/conventions/paragraph-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paragraph-conventions.yml
- group: design
  href: https://artifacts.apis.io/paragraph/errors/paragraph-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paragraph-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paragraph/lifecycle/paragraph-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paragraph-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paragraph/conformance/paragraph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paragraph-conformance.yml
- group: design
  href: https://artifacts.apis.io/paragraph/data-model/paragraph-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paragraph-data-model.yml
- group: agent
  href: https://artifacts.apis.io/paragraph/agentic-access/paragraph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paragraph-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paragraph/security/paragraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paragraph-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paragraph/scopes/paragraph-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paragraph-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/paragraph/plans/paragraph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paragraph-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paragraph/rate-limits/paragraph-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paragraph-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/paragraph/changelog/paragraph-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paragraph-changelog.yml
- group: build
  href: https://artifacts.apis.io/paragraph/mcp/paragraph-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/paragraph-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/paragraph/well-known/paragraph-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/paragraph-robots.txt
- group: company
  title: ''
  type: Website
  url: https://paragraph.com
- group: commercial
  href: https://artifacts.apis.io/paragraph/terms/paragraph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paragraph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paragraph/privacy/paragraph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paragraph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paragraph/eligibility/paragraph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paragraph-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paragraph/ai-preferences/paragraph-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paragraph-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paragraph/data-license/paragraph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paragraph-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paragraph-xyz/skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paragraph-xyz/publish-cli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://paragraph.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Paragraph is a web3-native publishing and newsletter platform where writers get a website, a newsletter, an owned subscriber list, and an AI agent that drafts, distributes, and maintains their publication. It supports custom domains, Substack import, subscriber management, and onchain monetization through writer coins and post coins. Paragraph ships a full public REST API (public.api.paragraph.com), an official TypeScript SDK, a CLI, a hosted Model Context Protocol server, and published Agent Skills so developers and AI agents can manage posts, publications, subscribers, and coins programmatically. Backed by Union Square Ventures.
finops:
- has_sources: true
  method: derived
  name: Paragraph Finops
  primary_unit: subscription
  service_category: ''
  slug: paragraph-finops
  template: false
image: https://paragraph.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.paragraph.com over HTTP; 20 tools listed.
  name: Paragraph MCP Server
  slug: paragraph
modified: '2026-08-13'
name: Paragraph
nav: Providers
network: true
overview: 'Paragraph publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analytics API, Auth API, Coins API, and 7 more. Tagged areas include Company, Publishing, Newsletters, Web3, and Content.


  The Paragraph catalog on APIs.io includes 1 Spectral governance ruleset.


  Paragraph''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Paragraph Plans Pricing
  plan_count: 4
  slug: paragraph-plans-pricing
- name: Paragraph Price Estimates
  plan_count: 0
  slug: paragraph-price-estimates
random_paper: 30
rate_limits:
- limit_count: 0
  name: Paragraph Rate Limits
  slug: paragraph-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Paragraph API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 3
  slug: paragraph-rules
scopes:
- name: Paragraph Scopes
  scope_count: 2
  slug: paragraph-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.45
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 59.3
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paragraph/paragraph-2026-08-07T191412.png
security:
- kind: authentication
  name: Paragraph Authentication
  slug: paragraph-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paragraph Domain Security
  slug: paragraph-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: paragraph-api
  slug: paragraph-api-SKILL
  url: https://artifacts.apis.io/paragraph/skills/paragraph-api-SKILL.md
- name: paragraph-cli
  slug: paragraph-cli-SKILL
  url: https://artifacts.apis.io/paragraph/skills/paragraph-cli-SKILL.md
slug: paragraph
tags:
- Company
- Publishing
- Newsletters
- Web3
- Content
- Blogging
- Creator Economy
website: https://paragraph.com
---
