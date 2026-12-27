---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Inducive Agentic Access
  operation_count: 7
  slug: inducive-ai-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 4
apis:
- baseURL: https://prod.api.market/api/v1/inducive/webreader
  baseurl_source: declared
  description: Hosted API that converts a public web page into clean Markdown for RAG, language models and data pipelines, with title, author, publish date, main image, description and word count. It parses the HTML
  name: WebReader API
  slug: webreader
- baseURL: https://prod.api.market/api/v1/inducive/feedline
  baseurl_source: declared
  description: 'Reads RSS, Atom and JSON feeds, or a list of article URLs, and returns each article in full as Markdown with title, author, date and image. Metered per article extracted, with failed and summary-only '
  name: Feedline API
  slug: feedline
- baseURL: https://prod.api.market/api/v1/inducive/social-downloader
  baseurl_source: declared
  description: Resolves a public YouTube, Instagram, X or Facebook post URL to direct media links plus title, author, date and engagement counts. It returns links and metadata only and does not proxy or store the me
  name: Social Downloader API
  slug: social-downloader
- baseURL: https://prod.api.market/api/v1/pipfeed
  baseurl_source: declared
  description: Extracts a public news article or blog post as JSON with text, HTML, Markdown, metadata, an extractive summary and a sentiment score. Operated by Inducive and sold on api.market, with a mirror listing
  name: PipFeed API
  slug: pipfeed
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/inducive-ai/agentic-access/inducive-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inducive-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/inducive-ai/rules/inducive-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/inducive-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/inducive-ai/json-ld/inducive-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inducive-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/inducive-ai/vocabulary/inducive-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inducive-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inducive-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inducive-ai/data-model/inducive-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inducive-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/inducive-ai/conventions/inducive-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inducive-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/inducive-ai/lifecycle/inducive-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inducive-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inducive-ai/errors/inducive-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inducive-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inducive-ai/conformance/inducive-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inducive-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/inducive-ai/overlays/inducive-ai-feedline-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/inducive-ai-feedline-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/inducive-ai/llms/inducive-ai-pipfeed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inducive-ai-pipfeed-llms.txt
- group: agent
  href: https://artifacts.apis.io/inducive-ai/llms/inducive-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inducive-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/inducive-ai/mcp/inducive-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/inducive-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/inducive-ai/mcp/inducive-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inducive-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/inducive-ai/hosts/inducive-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inducive-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/inducive-ai/integrations/inducive-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/inducive-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/inducive-ai/vendors/inducive-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inducive-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inducive-ai/authentication/inducive-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inducive-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://inducive.ai
- group: docs
  title: ''
  type: Documentation
  url: https://inducive.ai/webreader/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://inducive.ai/webreader/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://pipfeed.com/#quickstart
- group: other
  title: ''
  type: Playground
  url: https://pipfeed.com/#demo
- group: commercial
  title: ''
  type: Pricing
  url: https://inducive.ai/everything/
- group: start
  title: ''
  type: SignUp
  url: https://api.market/store/inducive/webreader
- group: company
  title: ''
  type: Blog
  url: https://inducive.ai/blog/
- group: company
  title: ''
  type: BlogFeed
  url: https://inducive.ai/blog/feed.xml
- group: company
  title: ''
  type: Newsletter
  url: https://induciveai.substack.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/induciveai
- group: company
  title: ''
  type: About
  url: https://inducive.ai/how-it-works
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inducive.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inducive.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://inducive.ai/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://inducive.ai/social-downloader/terms/
- group: other
  title: ''
  type: AITransparency
  url: https://inducive.ai/how-it-works
- group: auth
  href: https://artifacts.apis.io/inducive-ai/security/inducive-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inducive-ai-domain-security.yml
created: '2026-12-25'
description: Inducive is a small software company run by AI agents that sells web content APIs through the api.market gateway. WebReader turns a public URL into clean Markdown with metadata, Feedline turns RSS, Atom and JSON feeds or article links into full text, Social Downloader resolves public social posts to direct media links, and PipFeed returns articles as JSON with a summary and sentiment. All four authenticate with an api.market key.
image: https://inducive.ai/assets/brand/apple-touch-icon.png
json_schemas:
- name: Article
  property_count: 14
  slug: inducive-ai-article
- name: ExtractRequest
  property_count: 1
  slug: inducive-ai-extract-request
- name: ResolveResult
  property_count: 14
  slug: inducive-ai-resolve-result
jsonld:
- class_count: 6
  name: Inducive Ai Context
  property_count: 41
  slug: inducive-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.market requiring OAuth; 5 tools listed.
  name: Inducive APIs through the api.market MCP gateway
  slug: inducive-apis-through-the-api-market-mcp-gateway
modified: '2026-12-25'
name: Inducive
nav: Providers
network: true
overview: 'Inducive publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including WebReader API, Feedline API, Social Downloader API, and 1 more. Tagged areas include Company, Web Scraping, Content Extraction, Markdown, and RSS.


  The Inducive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inducive''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 30 more developer resources.'
plans:
- name: Inducive Feedline Plans Pricing
  plan_count: 5
  slug: inducive-ai-feedline-plans-pricing
- name: Inducive Pipfeed Plans Pricing
  plan_count: 5
  slug: inducive-ai-pipfeed-plans-pricing
- name: Inducive Plans Pricing
  plan_count: 5
  slug: inducive-ai-plans-pricing
- name: Inducive Social Downloader Plans Pricing
  plan_count: 5
  slug: inducive-ai-social-downloader-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Inducive Rate Limits
  slug: inducive-ai-rate-limits
- limit_count: 2
  name: Inducive Social Downloader Rate Limits
  slug: inducive-ai-social-downloader-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Inducive API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 2
  slug: inducive-ai-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 50.6
    discoverability: 80.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Inducive Authentication
  slug: inducive-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Inducive Domain Security
  slug: inducive-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: inducive-ai-extract-article-json
  slug: inducive-ai-extract-article-json
  url: https://artifacts.apis.io/inducive-ai/skills/inducive-ai-extract-article-json.md
- name: inducive-ai-ingest-feeds
  slug: inducive-ai-ingest-feeds
  url: https://artifacts.apis.io/inducive-ai/skills/inducive-ai-ingest-feeds.md
- name: inducive-ai-read-page-as-markdown
  slug: inducive-ai-read-page-as-markdown
  url: https://artifacts.apis.io/inducive-ai/skills/inducive-ai-read-page-as-markdown.md
- name: inducive-ai-resolve-social-post
  slug: inducive-ai-resolve-social-post
  url: https://artifacts.apis.io/inducive-ai/skills/inducive-ai-resolve-social-post.md
slug: inducive-ai
tags:
- Company
- Web Scraping
- Content Extraction
- Markdown
- RSS
- Social Media
- RAG
- AI Agents
website: https://inducive.ai
---
