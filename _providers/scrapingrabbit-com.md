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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ScrapingRabbit Agentic Access
  operation_count: 155
  slug: scrapingrabbit-com-agentic-access
  summary_line: 155 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only web scraping API returning JSON for social media, shopping, search, maps, finance and SEO data gathered from third-party sites. Each operation has a fixed credit cost; authenticate with an A
  name: ScrapingRabbit API
  slug: scrapingrabbit-api
artifact_total: 13
asyncapis:
- description: ''
  name: Scrapingrabbit Com Webhooks
  slug: scrapingrabbit-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/scrapingrabbit-com/agentic-access/scrapingrabbit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapingrabbit-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/scrapingrabbit-com/rate-limits/scrapingrabbit-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrapingrabbit-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrapingrabbit-com/plans/scrapingrabbit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapingrabbit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/rules/scrapingrabbit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapingrabbit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/json-ld/scrapingrabbit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapingrabbit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/vocabulary/scrapingrabbit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapingrabbit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scrapingrabbit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/asyncapi/scrapingrabbit-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scrapingrabbit-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/data-model/scrapingrabbit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapingrabbit-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/scrapingrabbit-com/cli/scrapingrabbit-com-cli.yml
  title: ''
  type: CLI
  url: cli/scrapingrabbit-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/scrapingrabbit-com/changelog/scrapingrabbit-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scrapingrabbit-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/conventions/scrapingrabbit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scrapingrabbit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/lifecycle/scrapingrabbit-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scrapingrabbit-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/errors/scrapingrabbit-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapingrabbit-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/errors/scrapingrabbit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapingrabbit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/conformance/scrapingrabbit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapingrabbit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrapingrabbit-com/llms/scrapingrabbit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrapingrabbit-com-llms.txt
- group: build
  href: https://artifacts.apis.io/scrapingrabbit-com/mcp/scrapingrabbit-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/scrapingrabbit-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scrapingrabbit-com/mcp/scrapingrabbit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrapingrabbit-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/scrapingrabbit-com/hosts/scrapingrabbit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapingrabbit-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/scrapingrabbit-com/packages/scrapingrabbit-com-packages.yml
  title: ''
  type: SDKs
  url: packages/scrapingrabbit-com-packages.yml
- group: build
  href: https://artifacts.apis.io/scrapingrabbit-com/packages/scrapingrabbit-com-packages.yml
  title: ''
  type: Packages
  url: packages/scrapingrabbit-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://scrapingrabbit.com/dashboard/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://scrapingrabbit.com/status
- group: auth
  title: ''
  type: Security
  url: https://scrapingrabbit.com/legal/security
- group: start
  title: ''
  type: Sandbox
  url: https://scrapingrabbit.com/dashboard/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://scrapingrabbit.com/free-tools/developer
- group: company
  title: ''
  type: Website
  url: https://scrapingrabbit.com
- group: docs
  title: ''
  type: Documentation
  url: https://scrapingrabbit.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://scrapingrabbit.com/apis
- group: commercial
  title: ''
  type: Pricing
  url: https://scrapingrabbit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://scrapingrabbit.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://scrapingrabbit.com/changelog
- group: start
  title: ''
  type: Login
  url: https://scrapingrabbit.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scrapingrabbit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapingrabbit.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapingrabbit.com/legal/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/scrapingrabbit/scrapingrabbit-mcp
- group: auth
  href: https://artifacts.apis.io/scrapingrabbit-com/authentication/scrapingrabbit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapingrabbit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scrapingrabbit-com/security/scrapingrabbit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapingrabbit-com-domain-security.yml
created: '2026-12-18'
description: 'ScrapingRabbit is a web scraping API: ready-made GET endpoints that return normalised JSON for public data from third-party sites, including YouTube, TikTok, Instagram, X, Amazon, Walmart, Google Search, Maps and News, app stores, marketplaces and SEO data. The data is scraped from those other services, not ScrapingRabbit''s own; its value is one interface, one API key (x-api-key header) and one credit-based billing model across many sources, plus an OpenAPI file, llms.txt, an MIT-licensed stdio MCP server and CLI.'
image: https://scrapingrabbit.com/opengraph-image?eb933f7e4c17914d
json_schemas:
- name: Envelope
  property_count: 4
  slug: scrapingrabbit-com-envelope
jsonld:
- class_count: 3
  name: Scrapingrabbit Com Context
  property_count: 12
  slug: scrapingrabbit-com-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 29 tools listed.
  name: ScrapingRabbit MCP server
  slug: scrapingrabbit-mcp-server
modified: '2026-12-18'
name: ScrapingRabbit
nav: Providers
network: true
overview: 'ScrapingRabbit publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Web Scraping, Data Extraction, Social Media, E-Commerce, and SEO.


  The ScrapingRabbit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ScrapingRabbit''s developer surface includes CLI, changelog, sandbox, documentation, API reference, pricing, engineering blog, and 33 more developer resources.'
plans:
- name: ScrapingRabbit Plans Pricing
  plan_count: 7
  slug: scrapingrabbit-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 6
  name: ScrapingRabbit Rate Limits
  slug: scrapingrabbit-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: ScrapingRabbit API Rules
  rule_count: 70
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 6
  slug: scrapingrabbit-com-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.03
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 78.6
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
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ScrapingRabbit Authentication
  slug: scrapingrabbit-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ScrapingRabbit Domain Security
  slug: scrapingrabbit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: seo-domain-check
  slug: scrapingrabbit-com-seo-domain-check
- name: youtube-video-research
  slug: scrapingrabbit-com-youtube-transcript
slug: scrapingrabbit-com
tags:
- Web Scraping
- Data Extraction
- Social Media
- E-Commerce
- SEO
- Search
- MCP
- Company
website: https://scrapingrabbit.com
---
