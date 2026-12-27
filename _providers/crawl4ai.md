---
access_model:
  confidence: high
  label: Freemium — instant 24-hour key, no signup; $7/mo Supporter tier
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://gate.crawl4ai.com/ (#pricing)
  - https://gate.crawl4ai.com/llms.txt
  trial: true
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
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 53.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The hosted Crawl4AI API. One key, plain JSON, one fast endpoint per job: POST /scrape turns a URL into clean Markdown or HTML, GET /search runs a browser-free multi-engine web search, GET /answer retu'
  name: Crawl4AI Cloud API
  slug: crawl4ai
- description: The versioned Crawl4AI cloud surface the first-party Cloud SDKs and the Claude Code plugin call. Covers POST /v1/markdown, /v1/screenshot (screenshot and PDF capture), /v1/extract (auto, LLM or reusab
  name: Crawl4AI Cloud v1 API
  slug: crawl4ai-v1
- description: The Apache-2.0 API server that ships inside the crawl4ai project and the unclecode/crawl4ai Docker image, serving on port 11235 on infrastructure the operator runs. Exposes /crawl, /crawl/stream, /cra
  name: Crawl4AI Self-Hosted API
  slug: crawl4ai-docker
- baseURL: https://gate.crawl4ai.com
  baseurl_source: declared
  description: The Crawl API from Crawl4AI — 2 operation(s) for crawl.
  name: Crawl4AI Crawl API
  phrasing_intents:
  - id: submitCrawlJob
    intent: Start a crawl job for a list of URLs
    question: How do I kick off a Crawl4AI job to scrape a batch of web pages?
  - id: getCrawlJob
    intent: Check a crawl job's status and results
    question: Is my crawl job finished yet, and where do I get the scraped results?
  phrasing_ops: 2
  slug: crawl4ai-crawl-api
artifact_total: 16
asyncapis:
- description: ''
  name: Crawl4Ai Webhooks
  slug: crawl4ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/crawl4ai/capabilities/crawl4ai-capability-edges.yml
  title: Crawl4AI Business Capability Map
  type: CapabilityMap
  url: capabilities/crawl4ai-capability-edges.yml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/unclecode/crawl4ai-cloud-sdk/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://crawl4ai.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gate.crawl4ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crawl4ai.com
- group: docs
  title: ''
  type: APIReference
  url: https://gate.crawl4ai.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.crawl4ai.com/core/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://docs.crawl4ai.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/jP8KfhDhyN
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unclecode
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/unclecode/crawl4ai
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/unclecode/crawl4ai/blob/main/ROADMAP.md
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crawl4ai
- group: build
  title: ''
  type: Integrations
  url: https://docs.crawl4ai.com/marketplace/
- group: commercial
  title: ''
  type: Pricing
  url: https://gate.crawl4ai.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://gate.crawl4ai.com/dashboard/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gate.crawl4ai.com/legal/#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gate.crawl4ai.com/legal/#privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://unclecode.github.io/crawl4ai-status/
- group: commercial
  href: https://artifacts.apis.io/crawl4ai/plans/crawl4ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawl4ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crawl4ai/rate-limits/crawl4ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawl4ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawl4ai/finops/crawl4ai-finops.yml
  title: ''
  type: FinOps
  url: finops/crawl4ai-finops.yml
- group: docs
  href: https://artifacts.apis.io/crawl4ai/openapi/_original/crawl4ai-platform-gateway-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/crawl4ai-platform-gateway-openapi.json
- group: other
  href: https://artifacts.apis.io/crawl4ai/overlays/crawl4ai-platform-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crawl4ai-platform-gateway-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crawl4ai/llms/crawl4ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawl4ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/crawl4ai/mcp/crawl4ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crawl4ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/crawl4ai/mcp/crawl4ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crawl4ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crawl4ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/crawl4ai/packages/crawl4ai-packages.yml
  title: ''
  type: Packages
  url: packages/crawl4ai-packages.yml
- group: build
  href: https://artifacts.apis.io/crawl4ai/packages/crawl4ai-packages.yml
  title: ''
  type: SDKs
  url: packages/crawl4ai-packages.yml
- group: build
  href: https://artifacts.apis.io/crawl4ai/cli/crawl4ai-cli.yml
  title: ''
  type: CLI
  url: cli/crawl4ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/crawl4ai/authentication/crawl4ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawl4ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/crawl4ai/errors/crawl4ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawl4ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crawl4ai/conventions/crawl4ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawl4ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/crawl4ai/conformance/crawl4ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawl4ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/crawl4ai/lifecycle/crawl4ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawl4ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/crawl4ai/lifecycle/crawl4ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/crawl4ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/crawl4ai/changelog/crawl4ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crawl4ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/crawl4ai/asyncapi/crawl4ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/crawl4ai-webhooks.yml
- group: start
  href: https://artifacts.apis.io/crawl4ai/sandbox/crawl4ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crawl4ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/crawl4ai/data-model/crawl4ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crawl4ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/crawl4ai/security/crawl4ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawl4ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crawl4ai/security/crawl4ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crawl4ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crawl4ai/security/crawl4ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/crawl4ai-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/crawl4ai/terms/crawl4ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crawl4ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crawl4ai/privacy/crawl4ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crawl4ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crawl4ai/eligibility/crawl4ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crawl4ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crawl4ai/data-license/crawl4ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crawl4ai-data-license.yml
created: '2026-03-27'
description: Crawl4AI is an open-source, Apache-2.0 web crawler and scraper built to turn any URL into clean, LLM-ready data — Markdown, typed JSON, screenshots, PDFs, or a map of every URL on a domain. Operated by CONTEXT4AI PTE LTD of Singapore and created by Hossein Tohidi (@unclecode), the project pairs a 79,000-star Python library and self-hostable Docker API server with a hosted Cloud API at gate.crawl4ai.com that serves scrape, search, answer, extract and bulk-job endpoints from three regions, plus a live remote MCP server that exposes the same capabilities to agents as five native tools. Self-hosting is free and unmetered; the hosted tier is free at 5,000 searches and 1,000 scrapes a month.
finops:
- has_sources: true
  method: derived
  name: Crawl4AI Finops
  primary_unit: credits
  service_category: ''
  slug: crawl4ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crawl4ai.png
layout: provider
mcp_servers:
- description: Crawl4AI ships a hosted, streamable-HTTP MCP server at https://gate.crawl4ai.com/mcp that exposes the Cloud API as five native agent tools. tools/list answers ANONYMOUSLY — the full tool set with comp
  name: Crawl4AI Cloud MCP Server
  slug: crawl4ai-cloud-mcp-server
modified: '2026-09-16'
name: Crawl4AI
nav: Providers
network: true
overview: 'Crawl4AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Crawl API, and 3 more. Tagged areas include AI Automation, Web Crawling, Web Scraping, Data Extraction, and Search.


  The Crawl4AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Crawl4AI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Crawl4AI Plans Pricing
  plan_count: 5
  slug: crawl4ai-plans-pricing
- name: Crawl4AI Price Estimates
  plan_count: 0
  slug: crawl4ai-price-estimates
random_paper: 31
rate_limits:
- limit_count: 8
  name: Crawl4AI Rate Limits
  slug: crawl4ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Crawl4AI API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: crawl4ai-rules
score:
  band: exemplar
  composite: 70.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.15
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 49.1
    developer_ergonomics: 86.0
    discoverability: 75.0
    operational_transparency: 95.2
  previous_composite: 70.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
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
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crawl4ai/crawl4ai-2026-06-20T175215.png
security:
- kind: authentication
  name: Crawl4AI Authentication
  slug: crawl4ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Crawl4AI Domain Security
  slug: crawl4ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Crawl4AI Vulnerability Disclosure
  slug: crawl4ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: crawl4ai-bulk-crawl-job
  slug: crawl4ai-bulk-crawl-job
  url: https://artifacts.apis.io/crawl4ai/skills/crawl4ai-bulk-crawl-job.md
- name: crawl4ai
  slug: crawl4ai-crawl4ai-provider-skill
  url: https://artifacts.apis.io/crawl4ai/skills/crawl4ai-crawl4ai-provider-skill.md
slug: crawl4ai
tags:
- AI Automation
- Web Crawling
- Web Scraping
- Data Extraction
- Search
- LLM Tooling
- Agents
- MCP
- Open Source
website: https://crawl4ai.com
---
