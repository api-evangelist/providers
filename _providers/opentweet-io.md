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
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: OpenTweet Agentic Access
  operation_count: 18
  slug: opentweet-io-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 2
apis:
- description: Hosted Streamable HTTP MCP server that gives AI agents tools to post, schedule, thread, recycle and analyze content on X, Bluesky and LinkedIn; authenticates with an ot_ Bearer key or OAuth, and is al
  name: OpenTweet MCP Server
  slug: opentweet-mcp-server
- baseURL: https://opentweet.io/api/v1
  baseurl_source: declared
  description: Account and connected X profiles
  name: OpenTweet Accounts API
  slug: opentweet-io-accounts-api
- baseURL: https://opentweet.io/api/v1
  baseurl_source: declared
  description: Posting analytics
  name: OpenTweet Analytics API
  slug: opentweet-io-analytics-api
- baseURL: https://opentweet.io/api/v1
  baseurl_source: declared
  description: Long-form X Articles
  name: OpenTweet Articles API
  slug: opentweet-io-articles-api
- baseURL: https://opentweet.io/api/v1
  baseurl_source: declared
  description: 'Where a post goes: X, Bluesky, LinkedIn, or any mix'
  name: OpenTweet Cross Posting API
  slug: opentweet-io-cross-posting-api
- baseURL: https://opentweet.io/api/v1
  baseurl_source: declared
  description: Upload media for posts
  name: OpenTweet Media API
  slug: opentweet-io-media-api
- baseURL: https://opentweet.io/api/v1
  baseurl_source: declared
  description: Create, schedule, and manage tweets and threads
  name: OpenTweet Posts API
  slug: opentweet-io-posts-api
artifact_total: 24
common:
- group: design
  title: ''
  type: Webhooks
  url: https://opentweet.io/glossary/webhook
- group: agent
  href: https://artifacts.apis.io/opentweet-io/agentic-access/opentweet-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opentweet-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/opentweet-io/rate-limits/opentweet-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentweet-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opentweet-io/plans/opentweet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opentweet-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opentweet-io/rules/opentweet-io-rules.yml
  title: ''
  type: Spectral
  url: rules/opentweet-io-rules.yml
- group: design
  href: https://artifacts.apis.io/opentweet-io/json-ld/opentweet-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opentweet-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/opentweet-io/vocabulary/opentweet-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opentweet-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opentweet-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opentweet-io/data-model/opentweet-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opentweet-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/opentweet-io/cli/opentweet-io-cli.yml
  title: ''
  type: CLI
  url: cli/opentweet-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/opentweet-io/changelog/opentweet-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opentweet-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/opentweet-io/conventions/opentweet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opentweet-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/opentweet-io/lifecycle/opentweet-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opentweet-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opentweet-io/errors/opentweet-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opentweet-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opentweet-io/conformance/opentweet-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentweet-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opentweet-io/llms/opentweet-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opentweet-io-llms.txt
- group: build
  href: https://artifacts.apis.io/opentweet-io/mcp/opentweet-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/opentweet-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opentweet-io/mcp/opentweet-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opentweet-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opentweet-io/well-known/opentweet-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opentweet-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/opentweet-io/hosts/opentweet-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opentweet-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/opentweet-io/integrations/opentweet-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opentweet-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/opentweet-io/packages/opentweet-io-packages.yml
  title: ''
  type: SDKs
  url: packages/opentweet-io-packages.yml
- group: build
  href: https://artifacts.apis.io/opentweet-io/packages/opentweet-io-packages.yml
  title: ''
  type: Packages
  url: packages/opentweet-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/opentweet-io/authentication/opentweet-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opentweet-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opentweet-io/security/opentweet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentweet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opentweet.io/
- group: docs
  title: ''
  type: Documentation
  url: https://opentweet.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://opentweet.io/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opentweet.io/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://opentweet.io/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://opentweet.io/help
- group: company
  title: ''
  type: Blog
  url: https://opentweet.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentweetio
- group: commercial
  title: ''
  type: Pricing
  url: https://opentweet.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opentweet.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opentweet.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://opentweet.io/changelog
- group: build
  title: ''
  type: Integrations
  url: https://opentweet.io/integrations
- group: agent
  title: ''
  type: LLMsTxt
  url: https://opentweet.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opentweet.io/privacy
created: '2026-12-25'
description: OpenTweet is a post scheduler and posting API for X (Twitter), Bluesky and LinkedIn built for AI agents, developers and creators. It offers a REST API at opentweet.io/api/v1 authenticated with a single ot_ API key (no X developer account or OAuth app needed), a hosted Streamable HTTP MCP server at mcp.opentweet.io/mcp plus a local npm MCP package, a command-line tool, an n8n community node, AI content generation, an evergreen recycling queue, X Articles publishing, cross-posting and built-in X analytics.
image: https://opentweet.io/img/og-image.png?v=3
json_schemas:
- name: ArticleList
  property_count: 2
  slug: opentweet-io-article-list
- name: CreateArticle
  property_count: 6
  slug: opentweet-io-create-article
- name: CreatePost
  property_count: 11
  slug: opentweet-io-create-post
- name: CrossPosting
  property_count: 4
  slug: opentweet-io-cross-posting
- name: Post
  property_count: 10
  slug: opentweet-io-post
- name: UpdateArticle
  property_count: 5
  slug: opentweet-io-update-article
jsonld:
- class_count: 15
  name: Opentweet Io Context
  property_count: 68
  slug: opentweet-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.opentweet.io over streamable HTTP requiring an API key; 44 tools listed.
  name: OpenTweet
  slug: opentweet
modified: '2026-12-25'
name: OpenTweet
nav: Providers
network: true
overview: 'OpenTweet publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Analytics API, Articles API, and 4 more. Tagged areas include Social Media, Twitter, X, Scheduling, and Bluesky.


  The OpenTweet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenTweet''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
plans:
- name: OpenTweet Plans Pricing
  plan_count: 3
  slug: opentweet-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: OpenTweet Rate Limits
  slug: opentweet-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: OpenTweet API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: opentweet-io-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.33
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenTweet Authentication
  slug: opentweet-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: OpenTweet Domain Security
  slug: opentweet-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: batch-schedule
  slug: opentweet-io-batch-schedule
  url: https://artifacts.apis.io/opentweet-io/skills/opentweet-io-batch-schedule.md
- name: post-and-schedule
  slug: opentweet-io-post-and-schedule
  url: https://artifacts.apis.io/opentweet-io/skills/opentweet-io-post-and-schedule.md
- name: publish-article
  slug: opentweet-io-publish-article
  url: https://artifacts.apis.io/opentweet-io/skills/opentweet-io-publish-article.md
slug: opentweet-io
tags:
- Social Media
- Twitter
- X
- Scheduling
- Bluesky
- LinkedIn
- MCP
- AI Agents
- Content Automation
- Analytics
website: https://opentweet.io/
---
