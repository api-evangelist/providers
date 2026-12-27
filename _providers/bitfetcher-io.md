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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BitFetcher Agentic Access
  operation_count: 1
  slug: bitfetcher-io-agentic-access
  summary_line: 1 operation
api_count: 2
apis:
- description: Create stealth Chromium browser sessions with a persistent device identity and a chosen proxy, connect Puppeteer or Playwright to the returned WebSocket URL, and list, inspect or cancel sessions. In b
  name: BitFetcher Cloud Browser API
  slug: cloud-browser-api
- description: Hosted Model Context Protocol server over Streamable HTTP that gives coding agents such as Claude Code, Cursor and OpenCode a scrape tool, account usage and a set of browser tools to create, drive and
  name: BitFetcher MCP Server
  slug: mcp-server
- baseURL: https://api.bitfetcher.io/v1
  baseurl_source: declared
  description: The Scrapify API API from BitFetcher, for scrapify api.
  name: BitFetcher Scrapify API
  slug: bitfetcher-io-scrapify-api-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/bitfetcher-io/agentic-access/bitfetcher-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitfetcher-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bitfetcher-io/rate-limits/bitfetcher-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitfetcher-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitfetcher-io/plans/bitfetcher-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitfetcher-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bitfetcher-io/rules/bitfetcher-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bitfetcher-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bitfetcher-io/json-ld/bitfetcher-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitfetcher-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitfetcher-io/vocabulary/bitfetcher-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitfetcher-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bitfetcher-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitfetcher-io/data-model/bitfetcher-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitfetcher-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitfetcher-io/conventions/bitfetcher-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitfetcher-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bitfetcher-io/authentication/bitfetcher-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitfetcher-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitfetcher.io/
- group: design
  href: https://artifacts.apis.io/bitfetcher-io/lifecycle/bitfetcher-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitfetcher-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitfetcher-io/errors/bitfetcher-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitfetcher-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bitfetcher-io/errors/bitfetcher-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitfetcher-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitfetcher-io/conformance/bitfetcher-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitfetcher-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/bitfetcher-io/overlays/bitfetcher-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitfetcher-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/bitfetcher-io/mcp/bitfetcher-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bitfetcher-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bitfetcher-io/mcp/bitfetcher-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitfetcher-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/bitfetcher-io/hosts/bitfetcher-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bitfetcher-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitfetcher-io/vendors/bitfetcher-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bitfetcher-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bitfetcher-io/security/bitfetcher-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitfetcher-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitfetcher.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitfetcher.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bitfetcher.io/api-overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bitfetcher.io/browser/quickstart.html
- group: commercial
  title: ''
  type: Pricing
  url: https://bitfetcher.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://bitfetcher.io/register
- group: start
  title: ''
  type: Login
  url: https://bitfetcher.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitfetcher.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitfetcher.io/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://docs.bitfetcher.io/faq.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bitfetcher.io/privacy-policy
created: '2026-12-24'
description: 'BitFetcher is a web scraping platform for developers and AI agents: a Scraping API that fetches any public page with headless-browser JavaScript rendering, rotating datacenter and residential proxies, anti-bot bypass, screenshots and AI data extraction; a Cloud Browser of stealth Chromium sessions driven over CDP with Puppeteer or Playwright; and a hosted MCP server that gives coding agents scraping and browser tools. Usage is billed in credits, charged only for successful 200 and 404 responses.'
image: https://bitfetcher.io/og-image.png
json_schemas:
- name: Response
  property_count: 10
  slug: bitfetcher-io-response
jsonld:
- class_count: 5
  name: Bitfetcher Io Context
  property_count: 26
  slug: bitfetcher-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bitfetcher.io over streamable HTTP requiring an API key; 17 tools listed.
  name: BitFetcher MCP Server
  slug: bitfetcher
modified: '2026-12-24'
name: BitFetcher
nav: Providers
network: true
overview: 'BitFetcher publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Scrapify API, and 2 more. Tagged areas include Web Scraping, Browser Automation, Proxies, Data Extraction, and MCP.


  The BitFetcher catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BitFetcher''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, FAQ, and 25 more developer resources.'
plans:
- name: BitFetcher Plans Pricing
  plan_count: 5
  slug: bitfetcher-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 18
  name: BitFetcher Rate Limits
  slug: bitfetcher-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: BitFetcher API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: bitfetcher-io-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 41.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.96
  coverage:
    artifact_dirs: 25
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 24.2
    developer_ergonomics: 41.3
    discoverability: 68.3
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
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
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: BitFetcher Authentication
  slug: bitfetcher-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BitFetcher Domain Security
  slug: bitfetcher-io-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 1
skills:
- name: scrape-a-web-page
  slug: bitfetcher-io-scrape-a-web-page
  url: https://artifacts.apis.io/bitfetcher-io/skills/bitfetcher-io-scrape-a-web-page.md
slug: bitfetcher-io
tags:
- Web Scraping
- Browser Automation
- Proxies
- Data Extraction
- MCP
- Company
website: https://bitfetcher.io/
---
