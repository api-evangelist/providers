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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Modash Agentic Access
  operation_count: 87
  slug: modash-io-agentic-access
  summary_line: 87 operations · 17 acting
api_count: 2
apis:
- description: Hosted remote MCP server (registry name io.modash/marketer) that connects Claude, ChatGPT, Cursor and other MCP clients to a Modash account over OAuth for creator discovery, lists, campaigns, outreach
  name: Modash Platform MCP
  slug: marketer-mcp
- description: Unauthenticated documentation MCP server announced by the docs.modash.io agent card, exposing describe-tools and execute tools for API discovery, endpoint details, security schemes and full-text searc
  name: Modash Docs MCP
  slug: docs-mcp
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: AI Search allows you to discover creators using natural language or image queries. Under the hood, it uses vector similarity search to find profiles and content that most closely match the concepts in
  name: Modash AI Search API
  slug: modash-io-ai-search-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: 'These endpoints return posts or summaries for the collaborations between influencers and brands. These APIs can help you monitor partnerships, analyze campaign performance, track competitor activity, '
  name: Modash Collaborations API
  slug: modash-io-collaborations-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: The Email Search API from Modash, for email search.
  name: Modash Email Search API
  slug: modash-io-email-search-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: API for receiving data about Instagram influencers
  name: Modash Instagram API
  slug: modash-io-instagram-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: Instagram Raw Data API allows you to get public data anonymously from Instagram. Access to this API is restricted. To get access to this API contact our support at [hello@modash.io](mailto:hello@modas
  name: Modash Instagram Raw Data API
  slug: modash-io-instagram-raw-data-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: System endpoints for service health and monitoring
  name: Modash System API
  slug: modash-io-system-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: API for receiving data about TikTok influencers
  name: Modash Tik Tok API
  slug: modash-io-tiktok-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: TikTok Raw Data API allows you to get public data anonymously from Tiktok. Access to this API is restricted. To get access to this API contact our support at [hello@modash.io](mailto:hello@modash.io).
  name: Modash TikTok Raw Data API
  slug: modash-io-tiktok-raw-data-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: API for Modash user account management
  name: Modash User Account API
  slug: modash-io-user-account-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: API for receiving data about YouTube influencers
  name: Modash YouTube API
  slug: modash-io-youtube-api
- baseURL: https://api.modash.io/v1
  baseurl_source: declared
  description: YouTube Raw Data API allows you to get public data anonymously from YouTube. Access to this API is restricted. To get access to this API contact our support at [hello@modash.io](mailto:hello@modash.io
  name: Modash YouTube Raw Data API
  slug: modash-io-youtube-raw-data-api
artifact_total: 30
common:
- group: start
  href: https://artifacts.apis.io/modash-io/sandbox/modash-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/modash-io-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/modash-io/agentic-access/modash-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modash-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/modash-io/rate-limits/modash-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modash-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/modash-io/plans/modash-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modash-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/modash-io/rules/modash-io-rules.yml
  title: ''
  type: Spectral
  url: rules/modash-io-rules.yml
- group: design
  href: https://artifacts.apis.io/modash-io/json-ld/modash-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/modash-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/modash-io/vocabulary/modash-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modash-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/modash-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/modash-io/data-model/modash-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modash-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/modash-io/changelog/modash-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modash-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/modash-io/conventions/modash-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modash-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://help.modash.io/en/articles/12959883-api-changelog
- group: design
  href: https://artifacts.apis.io/modash-io/lifecycle/modash-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modash-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/modash-io/errors/modash-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/modash-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/modash-io/errors/modash-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modash-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modash-io/conformance/modash-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modash-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/modash-io/overlays/modash-io-discovery-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modash-io-discovery-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/modash-io/llms/modash-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modash-io-llms.txt
- group: other
  href: https://artifacts.apis.io/modash-io/a2a/modash-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/modash-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/modash-io/mcp/modash-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/modash-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/modash-io/mcp/modash-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modash-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/modash-io/well-known/modash-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/modash-io-help-security.txt
- group: agent
  href: https://artifacts.apis.io/modash-io/well-known/modash-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modash-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/modash-io/hosts/modash-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/modash-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/modash-io/integrations/modash-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/modash-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/modash-io/vendors/modash-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/modash-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/modash-io/authentication/modash-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modash-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.modash.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.modash.io/influencer-marketing-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.modash.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.modash.io/products/discovery_api/openapi_doc/discovery
- group: start
  title: ''
  type: GettingStarted
  url: https://help.modash.io/en/articles/14035513-api-overview-and-getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.modash.io/en/
- group: company
  title: ''
  type: Blog
  url: https://www.modash.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.modash.io/influencer-marketing-api/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.modash.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modash.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modash.io/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.modash.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.modash.io/en/articles/12959883-api-changelog
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/23402327-46d03147-269c-4d6d-bd82-323c0997c43d?action=collection%2Ffork
- group: auth
  href: https://artifacts.apis.io/modash-io/security/modash-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modash-io-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://www.modash.io/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.modash.io/legal/privacy-policy
created: '2026-12-25'
description: 'Modash is an influencer marketing platform used by brands to discover creators on Instagram, TikTok and YouTube, manage creator relationships, run outreach, track campaign content and sales, and pay creators and affiliates. It sells two developer APIs separately from the platform: the Discovery API (creator search, lookalikes, audience reports, collaborations, email lookup and audience overlap) and the RAW API (real-time, unfiltered public profile, post, comment and hashtag data), plus a hosted MCP server that connects AI assistants to a Modash account.'
image: https://www.modash.io/_astro/og-social.hjx8Conr.jpg
json_schemas:
- name: CollaborationsPostsRequest
  property_count: 11
  slug: modash-io-collaborations-posts-request
- name: CollaborationsSummaryRequest
  property_count: 9
  slug: modash-io-collaborations-summary-request
- name: IGLookalikeRequest
  property_count: 8
  slug: modash-io-iglookalike-request
- name: TTLookalikeRequest
  property_count: 8
  slug: modash-io-ttlookalike-request
- name: TTTextAiSearchRequest
  property_count: 5
  slug: modash-io-tttext-ai-search-request
- name: YTLookalikeRequest
  property_count: 8
  slug: modash-io-ytlookalike-request
jsonld:
- class_count: 120
  name: Modash Io Context
  property_count: 197
  slug: modash-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at marketer.modash.io over streamable HTTP requiring OAuth.
  name: Modash Platform MCP
  slug: modash-platform-mcp
modified: '2026-12-25'
name: Modash
nav: Providers
network: true
overview: 'Modash publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including AI Search API, Collaborations API, Email Search API, and 10 more. Tagged areas include Company, Influencer Marketing, Creators, Social Media, and Marketing.


  The Modash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Modash''s developer surface includes sandbox, changelog, authentication, documentation, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: Modash Plans Pricing
  plan_count: 3
  slug: modash-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Modash Rate Limits
  slug: modash-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Modash API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 10
  slug: modash-io-rules
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.34
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 71.2
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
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
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Modash Authentication
  slug: modash-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Modash Domain Security
  slug: modash-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: modash-io-ai-search-with-lists
  slug: modash-io-ai-search-with-lists
  url: https://artifacts.apis.io/modash-io/skills/modash-io-ai-search-with-lists.md
- name: modash-io-creator-search-and-report
  slug: modash-io-creator-search-and-report
  url: https://artifacts.apis.io/modash-io/skills/modash-io-creator-search-and-report.md
- name: modash-io-raw-campaign-monitoring
  slug: modash-io-raw-campaign-monitoring
  url: https://artifacts.apis.io/modash-io/skills/modash-io-raw-campaign-monitoring.md
slug: modash-io
tags:
- Company
- Influencer Marketing
- Creators
- Social Media
- Marketing
- Analytics
- MCP
website: https://www.modash.io/
---
