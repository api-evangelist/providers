---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Web Scraper MCP Agentic Access
  operation_count: 8
  slug: webscrapermcp-com-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://webscrapermcp.com
  baseurl_source: declared
  description: 'Feedback: Report problems or ask for new data.'
  name: Web Scraper MCP Feedback API
  slug: webscrapermcp-com-feedback-api
- baseURL: https://webscrapermcp.com
  baseurl_source: declared
  description: 'Web: The open web: search it, read any public page as text, and list the links on a site.'
  name: Web Scraper MCP Web API
  slug: webscrapermcp-com-web-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/webscrapermcp-com/agentic-access/webscrapermcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webscrapermcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/webscrapermcp-com/plans/webscrapermcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webscrapermcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webscrapermcp-com/rules/webscrapermcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/webscrapermcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/webscrapermcp-com/json-ld/webscrapermcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webscrapermcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/webscrapermcp-com/vocabulary/webscrapermcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webscrapermcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webscrapermcp-com/data-model/webscrapermcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webscrapermcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/webscrapermcp-com/security/webscrapermcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/webscrapermcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/webscrapermcp-com/errors/webscrapermcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webscrapermcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webscrapermcp-com/conformance/webscrapermcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webscrapermcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webscrapermcp-com/llms/webscrapermcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webscrapermcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/webscrapermcp-com/well-known/webscrapermcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webscrapermcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/webscrapermcp-com/well-known/webscrapermcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webscrapermcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/webscrapermcp-com/well-known/webscrapermcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webscrapermcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/webscrapermcp-com/hosts/webscrapermcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webscrapermcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/webscrapermcp-com/vendors/webscrapermcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webscrapermcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webscrapermcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://webscrapermcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webscrapermcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://webscrapermcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://webscrapermcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://webscrapermcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://webscrapermcp.com/connect
- group: auth
  href: https://artifacts.apis.io/webscrapermcp-com/authentication/webscrapermcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webscrapermcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/webscrapermcp-com/security/webscrapermcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webscrapermcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webscrapermcp-com/security/webscrapermcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webscrapermcp-com-domain-security.yml
- group: company
  href: https://webscrapermcp.com/
  title: ''
  type: Website
  url: https://webscrapermcp.com/?ref=apisio
- group: docs
  title: ''
  type: Documentation
  url: https://webscrapermcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://webscrapermcp.com/openapi.json
- group: agent
  title: ''
  type: LLMs
  url: https://webscrapermcp.com/llms.txt
- group: agent
  title: ''
  type: MCPServer
  url: https://webscrapermcp.com/mcp
created: '2026-12-16'
description: Web Scraper MCP provides a web scraping API and MCP server that converts any public web page into clean Markdown, extracting the title, description, and links. It supports AI agents such as Claude, ChatGPT, and VS Code extensions, offering 1,000 free credits per month with pay‑as‑you‑go pricing thereafter. The service operates without requiring a browser, handling pages that load without sign‑in, and returns structured text suitable for downstream AI applications.
image: https://webscrapermcp.com/icon.png
jsonld:
- class_count: 1
  name: Webscrapermcp Com Context
  property_count: 6
  slug: webscrapermcp-com-context
layout: provider
mcp_servers:
- description: ''
  name: Web Scraper MCP MCP Server
  slug: mcp
modified: '2026-12-16'
name: Web Scraper MCP
nav: Providers
network: true
overview: 'Web Scraper MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Feedback API and Web API. Tagged areas include Company, Web Scraping, MCP, and Artificial Intelligence.


  The Web Scraper MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Web Scraper MCP''s developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, API reference, and 24 more developer resources.'
plans:
- name: Web Scraper MCP Plans Pricing
  plan_count: 5
  slug: webscrapermcp-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Web Scraper MCP API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: webscrapermcp-com-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 41.9
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Web Scraper MCP Authentication
  slug: webscrapermcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Web Scraper MCP Domain Security
  slug: webscrapermcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Web Scraper MCP Vulnerability Disclosure
  slug: webscrapermcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: webscrapermcp-com
tags:
- Company
- Web Scraping
- MCP
- Artificial Intelligence
website: https://webscrapermcp.com/
---
