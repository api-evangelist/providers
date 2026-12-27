---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.halonyx.io
  baseurl_source: declared
  description: 'REST gateway for dethrottled: multi-engine web search, page and file extraction with quality and provenance reporting, combined search-and-fetch, bounded research evidence bundles, persistent browser '
  name: dethrottled HTTP API
  slug: dethrottled-api
- description: Model Context Protocol server for dethrottled exposing search, fetch, research, search_and_fetch, crawl_site, corpus_search, drive, document, fetch_job and server_info tools. Runs locally over stdio (
  name: dethrottled MCP Server
  slug: dethrottled-mcp
artifact_total: 17
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/halonyx-io/dethrottled/blob/main/SECURITY.md
- group: operate
  href: https://artifacts.apis.io/halonyx-io/rate-limits/halonyx-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/halonyx-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/halonyx-io/rules/halonyx-io-rules.yml
  title: ''
  type: Spectral
  url: rules/halonyx-io-rules.yml
- group: design
  href: https://artifacts.apis.io/halonyx-io/json-ld/halonyx-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/halonyx-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/halonyx-io/vocabulary/halonyx-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/halonyx-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/halonyx-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/halonyx-io/data-model/halonyx-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/halonyx-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/halonyx-io/cli/halonyx-io-cli.yml
  title: ''
  type: CLI
  url: cli/halonyx-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/halonyx-io/changelog/halonyx-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/halonyx-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/halonyx-io/conventions/halonyx-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/halonyx-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/halonyx-io/security/halonyx-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/halonyx-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/halonyx-io/authentication/halonyx-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/halonyx-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/halonyx-io/dethrottled/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/halonyx-io/lifecycle/halonyx-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/halonyx-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/halonyx-io/conformance/halonyx-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halonyx-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/halonyx-io/mcp/halonyx-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/halonyx-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/halonyx-io/mcp/halonyx-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/halonyx-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/halonyx-io/hosts/halonyx-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/halonyx-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/halonyx-io/vendors/halonyx-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/halonyx-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/halonyx-io/packages/halonyx-io-packages.yml
  title: ''
  type: SDKs
  url: packages/halonyx-io-packages.yml
- group: build
  href: https://artifacts.apis.io/halonyx-io/packages/halonyx-io-packages.yml
  title: ''
  type: Packages
  url: packages/halonyx-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/halonyx-io/security/halonyx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halonyx-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://halonyx.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://halonyx.io/dethrottled/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/halonyx-io/dethrottled/blob/main/docs/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/halonyx-io/dethrottled/blob/v1.14.2/docs/HTTP-REFERENCE.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/halonyx-io/dethrottled/blob/main/docs/QUICKSTART.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/halonyx-io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/halonyx-io/dethrottled
- group: operate
  title: ''
  type: Support
  url: https://github.com/halonyx-io/dethrottled/issues
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/halonyx-io/dethrottled/blob/main/ROADMAP.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://halonyx.io/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/halonyx-io/dethrottled/releases
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://halonyx.io/privacy/
created: '2026-12-25'
description: Halonyx is an independent systems-engineering practice (halonyx.io) that designs, builds and operates secure systems - Microsoft 365 foundations, research and monitoring, private knowledge search and resilience work. It publishes dethrottled, an MIT-licensed, self-hosted web search, read, browser-drive and document-retention service for AI agents, distributed on PyPI and as Docker images, with a REST gateway and a Streamable HTTP MCP server. A hosted evaluation instance at api.halonyx.io is available by request only, with scoped bearer tokens (web, drive, corpus).
image: https://halonyx.io/assets/img/halonyx-home-card-2x.png?v=20261224
json_schemas:
- name: GetCorpusSearchResponse
  property_count: 5
  slug: halonyx-io-get-corpus-search-response
- name: PostDocumentsReadResponse
  property_count: 4
  slug: halonyx-io-post-documents-read-response
- name: PostExtractWithLinksRequest
  property_count: 29
  slug: halonyx-io-post-extract-with-links-request
- name: PostSearchAndFetchRequest
  property_count: 3
  slug: halonyx-io-post-search-and-fetch-request
- name: PostSearchAndFetchResponse
  property_count: 5
  slug: halonyx-io-post-search-and-fetch-response
- name: PostSearchRequest
  property_count: 21
  slug: halonyx-io-post-search-request
jsonld:
- class_count: 38
  name: Halonyx Io Context
  property_count: 100
  slug: halonyx-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.halonyx.io requiring an API key; 10 tools listed.
  name: Halonyx MCP Server
  slug: dethrottled
modified: '2026-12-25'
name: Halonyx
nav: Providers
network: true
overview: 'Halonyx is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including dethrottled HTTP API, and 1 more. Tagged areas include Company, AI Agents, Web Search, Web Scraping, and MCP.


  The Halonyx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Halonyx''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 27 more developer resources.'
plans:
- name: Halonyx Plans Pricing
  plan_count: 0
  slug: halonyx-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Halonyx Rate Limits
  slug: halonyx-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Halonyx API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: halonyx-io-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 43.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.38
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 76.7
    discoverability: 68.3
    operational_transparency: 69.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Halonyx Authentication
  slug: halonyx-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Halonyx Domain Security
  slug: halonyx-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Halonyx Vulnerability Disclosure
  slug: halonyx-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: dethrottled-web
  slug: halonyx-io-dethrottled-web
  url: https://artifacts.apis.io/halonyx-io/skills/halonyx-io-dethrottled-web.md
slug: halonyx-io
tags:
- Company
- AI Agents
- Web Search
- Web Scraping
- MCP
- Open Source
- Self-Hosted
- Browser Automation
- Research
website: https://halonyx.io/
---
