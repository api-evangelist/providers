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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CrawlConsole Agentic Access
  operation_count: 3
  slug: crawlconsole-com-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://crawlconsole.com
  baseurl_source: declared
  description: The Agentic commerce API from CrawlConsole — 1 operation(s) for agentic commerce.
  name: CrawlConsole Agentic commerce API
  slug: crawlconsole-com-agentic-commerce-api
- baseURL: https://crawlconsole.com
  baseurl_source: declared
  description: The Backlinks API from CrawlConsole — 1 operation(s) for backlinks.
  name: CrawlConsole Backlinks API
  slug: crawlconsole-com-backlinks-api
- baseURL: https://crawlconsole.com
  baseurl_source: declared
  description: The WebMCP API from CrawlConsole — 1 operation(s) for webmcp.
  name: CrawlConsole Web MCP API
  slug: crawlconsole-com-webmcp-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/crawlconsole-com/capabilities/crawlconsole-com-capability-edges.yml
  title: CrawlConsole Business Capability Map
  type: CapabilityMap
  url: capabilities/crawlconsole-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/crawlconsole-com/integrations/crawlconsole-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crawlconsole-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/crawlconsole-com/agentic-access/crawlconsole-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crawlconsole-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/crawlconsole-com/rate-limits/crawlconsole-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlconsole-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawlconsole-com/plans/crawlconsole-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlconsole-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crawlconsole-com/rules/crawlconsole-com-rules.yml
  title: ''
  type: Spectral
  url: rules/crawlconsole-com-rules.yml
- group: design
  href: https://artifacts.apis.io/crawlconsole-com/vocabulary/crawlconsole-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crawlconsole-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crawlconsole-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/crawlconsole-com/changelog/crawlconsole-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crawlconsole-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/crawlconsole-com/conventions/crawlconsole-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawlconsole-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/crawlconsole-com/authentication/crawlconsole-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlconsole-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/crawlconsole-com/lifecycle/crawlconsole-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawlconsole-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawlconsole-com/errors/crawlconsole-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawlconsole-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crawlconsole-com/conformance/crawlconsole-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawlconsole-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/crawlconsole-com/overlays/crawlconsole-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crawlconsole-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crawlconsole-com/llms/crawlconsole-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlconsole-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/crawlconsole-com/llms/crawlconsole-com-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlconsole-com-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/crawlconsole-com/mcp/crawlconsole-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crawlconsole-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crawlconsole-com/mcp/crawlconsole-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crawlconsole-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crawlconsole-com/well-known/crawlconsole-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crawlconsole-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/crawlconsole-com/hosts/crawlconsole-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crawlconsole-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/crawlconsole-com/vendors/crawlconsole-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crawlconsole-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/crawlconsole-com/packages/crawlconsole-com-packages.yml
  title: ''
  type: SDKs
  url: packages/crawlconsole-com-packages.yml
- group: build
  href: https://artifacts.apis.io/crawlconsole-com/packages/crawlconsole-com-packages.yml
  title: ''
  type: Packages
  url: packages/crawlconsole-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/crawlconsole-com/security/crawlconsole-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlconsole-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawlconsole.com/
- group: docs
  title: ''
  type: Documentation
  url: https://crawlconsole.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://crawlconsole.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://crawlconsole.com/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://crawlconsole.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://crawlconsole.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://crawlconsole.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crawlconsole.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crawlconsole.com/privacy
- group: commercial
  href: https://artifacts.apis.io/crawlconsole-com/terms/crawlconsole-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crawlconsole-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crawlconsole-com/privacy/crawlconsole-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crawlconsole-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crawlconsole-com/eligibility/crawlconsole-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crawlconsole-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crawlconsole-com/ai-preferences/crawlconsole-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crawlconsole-com-ai-preferences.yml
created: '2026-11-04'
description: CrawlConsole is an Agent Experience (AX) analytics suite that shows how AI agents and search crawlers use a website, helping teams optimize for visibility, crawlability and usability by AI. It offers crawler analytics, Common Crawl-based backlink intelligence and web graph analysis, a WebMCP tag and on-page builder for publishing structured agent actions, integrations with Google Search Console and Bing Webmaster Tools, an API, and an MCP server for querying CrawlConsole data from AI agents.
image: https://crawlconsole.com/images/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at crawlconsole.com over streamable HTTP requiring an API key; 16 tools listed.
  name: CrawlConsole MCP
  slug: crawlconsole-mcp
modified: '2026-11-04'
name: CrawlConsole
nav: Providers
network: true
overview: 'CrawlConsole publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agentic commerce API, Backlinks API, and Web MCP API. Tagged areas include Company, AI Agents, Analytics, SEO, and Web Crawlers.


  The CrawlConsole catalog on APIs.io includes 1 Spectral governance ruleset.


  CrawlConsole''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: CrawlConsole Plans Pricing
  plan_count: 3
  slug: crawlconsole-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: CrawlConsole Rate Limits
  slug: crawlconsole-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: CrawlConsole API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: crawlconsole-com-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.47
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CrawlConsole Authentication
  slug: crawlconsole-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CrawlConsole Domain Security
  slug: crawlconsole-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: crawlconsole-com-agentic-readiness-audit
  slug: crawlconsole-com-agentic-readiness-audit
  url: https://artifacts.apis.io/crawlconsole-com/skills/crawlconsole-com-agentic-readiness-audit.md
- name: crawlconsole-com-domain-authority-lookup
  slug: crawlconsole-com-domain-authority-lookup
  url: https://artifacts.apis.io/crawlconsole-com/skills/crawlconsole-com-domain-authority-lookup.md
slug: crawlconsole-com
tags:
- Company
- AI Agents
- Analytics
- SEO
- Web Crawlers
- Backlinks
- MCP
- WebMCP
website: https://crawlconsole.com/
---
