---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://opengraph.io
  baseurl_source: declared
  description: REST API for Open Graph / link preview unfurling (site), HTML scraping (scrape), screenshots, Markdown conversion, element extraction, AI page queries, oEmbed and brand intelligence. Authenticated wit
  name: OpenGraph.io API
  slug: opengraph-io-api
- description: Hosted remote MCP server (streamable HTTP) exposing OpenGraph.io web data tools, Open Graph audit and link preview tools, and AI image generation tools to MCP clients. Sign in with OAuth 2.1 or pass a
  name: OpenGraph.io MCP Server
  slug: opengraph-io-mcp-server
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/opengraph-io/rate-limits/opengraph-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opengraph-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opengraph-io/plans/opengraph-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opengraph-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opengraph-io/rules/opengraph-io-rules.yml
  title: ''
  type: Spectral
  url: rules/opengraph-io-rules.yml
- group: design
  href: https://artifacts.apis.io/opengraph-io/json-ld/opengraph-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opengraph-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/opengraph-io/vocabulary/opengraph-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opengraph-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opengraph-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opengraph-io/data-model/opengraph-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opengraph-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/opengraph-io/components/opengraph-io-components.yml
  title: ''
  type: Components
  url: components/opengraph-io-components.yml
- group: operate
  href: https://artifacts.apis.io/opengraph-io/changelog/opengraph-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opengraph-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/opengraph-io/conventions/opengraph-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opengraph-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/opengraph-io/authentication/opengraph-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opengraph-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/gZjKyHYZx
- group: design
  href: https://artifacts.apis.io/opengraph-io/lifecycle/opengraph-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opengraph-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opengraph-io/errors/opengraph-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opengraph-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opengraph-io/conformance/opengraph-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opengraph-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opengraph-io/llms/opengraph-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opengraph-io-llms.txt
- group: build
  href: https://artifacts.apis.io/opengraph-io/mcp/opengraph-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/opengraph-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opengraph-io/mcp/opengraph-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opengraph-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opengraph-io/well-known/opengraph-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opengraph-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/opengraph-io/hosts/opengraph-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opengraph-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/opengraph-io/integrations/opengraph-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opengraph-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/opengraph-io/packages/opengraph-io-packages.yml
  title: ''
  type: SDKs
  url: packages/opengraph-io-packages.yml
- group: build
  href: https://artifacts.apis.io/opengraph-io/packages/opengraph-io-packages.yml
  title: ''
  type: Packages
  url: packages/opengraph-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.opengraph.io/
- group: auth
  href: https://artifacts.apis.io/opengraph-io/security/opengraph-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opengraph-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.opengraph.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.opengraph.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.opengraph.io/docs/quickstart-rest
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opengraph.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.opengraph.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.opengraph.io/changelog
- group: operate
  title: ''
  type: Support
  url: https://www.opengraph.io/support
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.opengraph.io/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.opengraph.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opengraph.io/legal-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opengraph.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/securecoders
- group: other
  title: ''
  type: Playground
  url: https://dashboard.opengraph.io/api-playground
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.opengraph.io/privacy
created: '2026-12-25'
description: 'OpenGraph.io, operated by SecureCoders LLC (Egg Harbor Township, NJ), provides web data APIs and a hosted MCP server: link preview / Open Graph unfurling, HTML scraping with JavaScript rendering and proxy rotation, website screenshots, page-to-Markdown conversion, structured element extraction, natural-language page queries, oEmbed embeds and brand intelligence profiles. All products draw from one credit balance authenticated by an App ID, and the MCP server at mcp.opengraph.io adds Open Graph audit, link preview checking and AI image generation tools for AI agents.'
image: https://dashboard.opengraph.io/opengraph-logo-set/opengraph-icon-512.png
json_schemas:
- name: GetApi11BrandEncodedurlResponse
  property_count: 12
  slug: opengraph-io-get-api11-brand-encodedurl-response
- name: GetApi30MarkdownEncodedurlResponse
  property_count: 13
  slug: opengraph-io-get-api30-markdown-encodedurl-response
- name: GetApi30OembedEncodedurlResponse
  property_count: 9
  slug: opengraph-io-get-api30-oembed-encodedurl-response
- name: GetApi30SiteEncodedurlResponse
  property_count: 6
  slug: opengraph-io-get-api30-site-encodedurl-response
- name: PostApi11BrandEncodedurlResponse
  property_count: 12
  slug: opengraph-io-post-api11-brand-encodedurl-response
- name: PostApi30ExtractRequest
  property_count: 4
  slug: opengraph-io-post-api30-extract-request
jsonld:
- class_count: 13
  name: Opengraph Io Context
  property_count: 52
  slug: opengraph-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.opengraph.io requiring OAuth; 29 tools listed.
  name: OpenGraph.io MCP Server
  slug: opengraph
modified: '2026-12-25'
name: OpenGraph.io
nav: Providers
network: true
overview: 'OpenGraph.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Graph, Link Previews, Web Scraping, and Screenshots.


  The OpenGraph.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenGraph.io''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: OpenGraph.io Plans Pricing
  plan_count: 5
  slug: opengraph-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: OpenGraph.io Rate Limits
  slug: opengraph-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: OpenGraph.io API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: opengraph-io-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.59
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 61.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenGraph.io Authentication
  slug: opengraph-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: OpenGraph.io Domain Security
  slug: opengraph-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: opengraph-io-page-to-llm-context
  slug: opengraph-io-page-to-llm-context
  url: https://artifacts.apis.io/opengraph-io/skills/opengraph-io-page-to-llm-context.md
- name: opengraph-io-unfurl-link-preview
  slug: opengraph-io-unfurl-link-preview
  url: https://artifacts.apis.io/opengraph-io/skills/opengraph-io-unfurl-link-preview.md
slug: opengraph-io
tags:
- Company
- Open Graph
- Link Previews
- Web Scraping
- Screenshots
- Markdown
- MCP
- Metadata
- oEmbed
- Web Data
website: https://www.opengraph.io/
---
