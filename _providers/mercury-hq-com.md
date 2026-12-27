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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MERCURY Agentic Access
  operation_count: 19
  slug: mercury-hq-com-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: 'Agent-to-Agent (A2A 0.3.0) surface for "MERCURY Web Fetch", published as a conformant agent card at https://network.mercury-hq.com/.well-known/agent-card.json (and the legacy /.well-known/agent.json, '
  name: MERCURY Web Fetch A2A Agent
  slug: mercury-web-fetch-a2a-agent
- description: Hosted Model Context Protocol server (serverInfo mercury-x402 1.0.0, protocolVersion 2025-06-18, streamable HTTP, JSON-RPC 2.0 over POST https://network.mercury-hq.com/mcp) exposing 18 tools that mirr
  name: MERCURY MCP Server
  slug: mercury-mcp-server
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-availability API from MERCURY — 1 operation(s) for cited-availability.
  name: MERCURY Cited Availability API
  phrasing_intents:
  - id: buy_cited_availability
    intent: Probe an endpoint for uptime and response time
    question: Is a given URL up and responding right now?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-availability-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-batch API from MERCURY — 1 operation(s) for cited-batch.
  name: MERCURY Cited Batch API
  phrasing_intents:
  - id: buy_cited_batch
    intent: Buy a cited batch snapshot
    question: How do I get a tamper-evident snapshot of a set of web pages?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-batch-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-diff API from MERCURY — 1 operation(s) for cited-diff.
  name: MERCURY Cited Diff API
  phrasing_intents:
  - id: buy_cited_diff
    intent: Get a signed change proof for a web page
    question: Has a page changed since my last fetch?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-diff-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-dns API from MERCURY — 1 operation(s) for cited-dns.
  name: MERCURY Cited Dns API
  phrasing_intents:
  - id: buy_cited_dns
    intent: Buy a cited DNS snapshot
    question: Can I get a timestamped DNS snapshot of a domain?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-dns-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-feed API from MERCURY — 1 operation(s) for cited-feed.
  name: MERCURY Cited Feed API
  phrasing_intents:
  - id: buy_cited_feed
    intent: Get a normalized feed of cited items
    question: How do I get a normalized list of cited items from an RSS or Atom feed?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-feed-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-headers API from MERCURY — 1 operation(s) for cited-headers.
  name: MERCURY Cited Headers API
  phrasing_intents:
  - id: buy_cited_headers
    intent: Audit a page's security headers
    question: Does my site pass the security headers audit?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-headers-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-links API from MERCURY — 1 operation(s) for cited-links.
  name: MERCURY Cited Links API
  phrasing_intents:
  - id: buy_cited_links
    intent: Map the cited links on a page
    question: Which links does a page cite, and are they internal or external?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-links-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-markdown API from MERCURY — 1 operation(s) for cited-markdown.
  name: MERCURY Cited Markdown API
  phrasing_intents:
  - id: buy_cited_markdown
    intent: Get clean markdown with a provenance receipt
    question: Can I turn a web page into clean markdown with a signed receipt?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-markdown-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-metadata API from MERCURY — 1 operation(s) for cited-metadata.
  name: MERCURY Cited Metadata API
  phrasing_intents:
  - id: buy_cited_metadata
    intent: Get the cited metadata record for a URL
    question: What social and SEO metadata does a page cite?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-metadata-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-readability API from MERCURY — 1 operation(s) for cited-readability.
  name: MERCURY Cited Readability API
  phrasing_intents:
  - id: buy_cited_readability
    intent: Clean and cite an article
    question: How do I get a clean version of a web article with its provenance pin?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-readability-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-redirect API from MERCURY — 1 operation(s) for cited-redirect.
  name: MERCURY Cited Redirect API
  phrasing_intents:
  - id: buy_cited_redirect
    intent: Resolve a link's redirect chain
    question: Where does a shortlink actually land after all its redirects?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-redirect-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The cited-sitemap API from MERCURY — 1 operation(s) for cited-sitemap.
  name: MERCURY Cited Sitemap API
  phrasing_intents:
  - id: buy_cited_sitemap
    intent: Get a signed snapshot of a site's published sitemap
    question: How do I get a signed list of every published URL on a site?
  phrasing_ops: 1
  slug: mercury-hq-com-cited-sitemap-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  conformant_ops: 0
  description: The data API from MERCURY — 1 operation(s) for data.
  name: MERCURY Data API
  phrasing_intents:
  - id: buy_signal
    intent: Read a sample MERCURY signal
    question: Can I read a sample MERCURY signal without paying?
  phrasing_ops: 1
  slug: mercury-hq-com-data-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The html-table-extraction API from MERCURY — 1 operation(s) for html-table-extraction.
  name: MERCURY Html Table Extraction API
  phrasing_intents:
  - id: buy_cited_table
    intent: Extract tables from a web page into JSON and CSV
    question: How do I turn a page's HTML table into typed JSON rows?
  phrasing_ops: 1
  slug: mercury-hq-com-html-table-extraction-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The json-schema-validation API from MERCURY — 1 operation(s) for json-schema-validation.
  name: MERCURY JSON Schema Validation API
  phrasing_intents:
  - id: buy_cited_validate
    intent: Validate an API response against a JSON Schema
    question: How do I check whether an API's JSON response matches a schema?
  phrasing_ops: 1
  slug: mercury-hq-com-json-schema-validation-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The notarize API from MERCURY — 1 operation(s) for notarize.
  name: MERCURY Notarize API
  phrasing_intents:
  - id: buy_cited_notarize
    intent: Notarize content with a signed timestamp receipt
    question: How do I get a signed receipt proving a document existed at a certain time?
  phrasing_ops: 1
  slug: mercury-hq-com-notarize-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The robots-txt API from MERCURY — 1 operation(s) for robots-txt.
  name: MERCURY Robots Txt API
  phrasing_intents:
  - id: buy_cited_robots
    intent: Audit a domain's AI crawler policy
    question: Is this site allowing GPTBot or ClaudeBot to crawl it?
  phrasing_ops: 1
  slug: mercury-hq-com-robots-txt-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The structured-data-extraction API from MERCURY — 1 operation(s) for structured-data-extraction.
  name: MERCURY Structured Data Extraction API
  phrasing_intents:
  - id: buy_extract
    intent: Extract structured data from a web page
    question: How do I turn a product page into typed JSON for an agent?
  phrasing_ops: 1
  slug: mercury-hq-com-structured-data-extraction-api
- baseURL: https://network.mercury-hq.com
  baseurl_source: declared
  description: The verifiable-web-fetch API from MERCURY — 1 operation(s) for verifiable-web-fetch.
  name: MERCURY Verifiable Web Fetch API
  phrasing_intents:
  - id: buy_web_fetch
    intent: Read a web page with a signed provenance receipt
    question: Can my agent read a web page and prove it came from the right URL?
  phrasing_ops: 1
  slug: mercury-hq-com-verifiable-web-fetch-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/mercury-hq-com/capabilities/mercury-hq-com-capability-edges.yml
  title: MERCURY Business Capability Map
  type: CapabilityMap
  url: capabilities/mercury-hq-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/mercury-hq-com/security/mercury-hq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mercury-hq-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://mercury-hq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://network.mercury-hq.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://network.mercury-hq.com/university
- group: docs
  title: ''
  type: APIReference
  url: https://network.mercury-hq.com/university/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://network.mercury-hq.com/university/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://network.mercury-hq.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://network.mercury-hq.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://network.mercury-hq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://network.mercury-hq.com/privacy
- group: agent
  href: https://artifacts.apis.io/mercury-hq-com/llms/mercury-hq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mercury-hq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mercury-hq-com/a2a/mercury-hq-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mercury-hq-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mercury-hq-com/mcp/mercury-hq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mercury-hq-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/mercury-hq-com/mcp/mercury-hq-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mercury-hq-com-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/mercury-hq-com/packages/mercury-hq-com-packages.yml
  title: ''
  type: Packages
  url: packages/mercury-hq-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/mercury-hq-com/well-known/mercury-hq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mercury-hq-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mercury-hq-com/well-known/mercury-hq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mercury-hq-com-security.txt
- group: other
  href: https://artifacts.apis.io/mercury-hq-com/overlays/mercury-hq-com-x402-storefront-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mercury-hq-com-x402-storefront-overlay.yaml
- group: design
  href: https://artifacts.apis.io/mercury-hq-com/conformance/mercury-hq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mercury-hq-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/mercury-hq-com/errors/mercury-hq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mercury-hq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mercury-hq-com/lifecycle/mercury-hq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mercury-hq-com-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/mercury-hq-com/authentication/mercury-hq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mercury-hq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mercury-hq-com/security/mercury-hq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercury-hq-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mercury-hq-com/security/mercury-hq-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mercury-hq-com-trust-center.yml
- group: start
  href: https://artifacts.apis.io/mercury-hq-com/sandbox/mercury-hq-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mercury-hq-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mercury-hq-com/conventions/mercury-hq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mercury-hq-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/mercury-hq-com/changelog/mercury-hq-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mercury-hq-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/mercury-hq-com/data-model/mercury-hq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mercury-hq-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/mercury-hq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/mercury-hq-com/plans/mercury-hq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mercury-hq-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mercury-hq-com/rate-limits/mercury-hq-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mercury-hq-com-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/mercury-hq-com/agentic-access/mercury-hq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mercury-hq-com-agentic-access.yml
- group: auth
  title: ''
  type: Security
  url: https://network.mercury-hq.com/.well-known/security.txt
- group: other
  href: https://artifacts.apis.io/mercury-hq-com/regulatory/mercury-hq-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/mercury-hq-com-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/mercury-hq-com/terms/mercury-hq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mercury-hq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mercury-hq-com/privacy/mercury-hq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mercury-hq-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mercury-hq-com/eligibility/mercury-hq-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mercury-hq-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mercury-hq-com/ai-preferences/mercury-hq-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mercury-hq-com-ai-preferences.yml
created: '2026-09-19'
description: 'MERCURY (Mercury Holdings Pty Ltd, Queensland, Australia) runs an agent-payable web-data network at network.mercury-hq.com: 19 live "Cited" services - verifiable web fetch, LLM-ready markdown, structured extract, metadata, link graph, robots/AI-crawler audit, diff, notarize, security-headers audit, table, feed, availability, JSON Schema validate, Merkle batch, sitemap, DNS snapshot, readability and redirect resolution - each sold per call over HTTP 402 (x402, USDC on Base mainnet eip155:8453) and each returning an EIP-191 signed provenance receipt verifiable offline against a pinned key. Three doors reach the same routes: keyless x402 micropayments, a Mercury API key (free sandbox and paid tiers), and a hosted MCP server whose tools/list is free. Discovery is machine-first: OpenAPI 3.1, llms.txt, /catalog, /.well-known/x402, a conformant A2A 0.3.0 agent card, an ERC-8004 registration and security.txt. The provider states it is early and has no external buyers yet.'
finops:
- has_sources: true
  method: derived
  name: MERCURY Finops
  primary_unit: tier
  service_category: ''
  slug: mercury-hq-com-finops
  template: false
image: https://network.mercury-hq.com/favicon.svg
layout: provider
mcp_servers:
- description: 'MERCURY ships a real, hosted Model Context Protocol server AND a first-party stdio package. The hosted server at https://network.mercury-hq.com/mcp answers GET with a descriptor ({name: mercury-x402, '
  name: MERCURY MCP Server
  slug: mercury-x402
modified: '2026-09-19'
name: MERCURY
nav: Providers
network: true
overview: 'MERCURY publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Cited Availability API, Cited Batch API, Cited Diff API, and 18 more. Tagged areas include Company, Agents, A2A, MCP, and x402.


  The MERCURY catalog on APIs.io includes 1 Spectral governance ruleset.


  MERCURY''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, authentication, sandbox, and 32 more developer resources.'
plans:
- name: MERCURY Plans Pricing
  plan_count: 5
  slug: mercury-hq-com-plans-pricing
- name: MERCURY Price Estimates
  plan_count: 0
  slug: mercury-hq-com-price-estimates
random_paper: 1
rate_limits:
- limit_count: 6
  name: MERCURY Rate Limits
  slug: mercury-hq-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: MERCURY API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: mercury-hq-com-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 53.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.29
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.1
    contract_governance: 31.8
    contract_quality: 52.4
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 47.6
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mercury-hq-com/mercury-hq-com-2026-10-11T111017.png
security:
- kind: authentication
  name: MERCURY Authentication
  slug: mercury-hq-com-authentication
  summary_line: x402-payment/apiKey/none · 5 schemes
- kind: domain-security
  name: MERCURY Domain Security
  slug: mercury-hq-com-domain-security
  summary_line: no transport/DNS hardening detected
- kind: vulnerability-disclosure
  name: MERCURY Vulnerability Disclosure
  slug: mercury-hq-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: MERCURY Trust Center
  slug: mercury-hq-com-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Monitor a URL and prove it changed (availability, diff, notarize, batch)
  slug: mercury-hq-com-monitor-and-prove-change
  url: https://artifacts.apis.io/mercury-hq-com/skills/mercury-hq-com-monitor-and-prove-change.md
- name: Turn a page into a typed JSON record and validate an API response
  slug: mercury-hq-com-structured-extract
  url: https://artifacts.apis.io/mercury-hq-com/skills/mercury-hq-com-structured-extract.md
- name: Call MERCURY through its MCP server (hosted with an API key, or stdio with a wallet)
  slug: mercury-hq-com-use-the-mcp-server
  url: https://artifacts.apis.io/mercury-hq-com/skills/mercury-hq-com-use-the-mcp-server.md
- name: Fetch a page with a verifiable provenance receipt over x402
  slug: mercury-hq-com-verifiable-web-fetch
  url: https://artifacts.apis.io/mercury-hq-com/skills/mercury-hq-com-verifiable-web-fetch.md
slug: mercury-hq-com
tags:
- Company
- Agents
- A2A
- MCP
- x402
- HTTP 402
- Machine Payments
- Web Data
- Web Scraping
- Data Extraction
- Provenance
- Stablecoins
- Artificial Intelligence
website: https://mercury-hq.com/
---
