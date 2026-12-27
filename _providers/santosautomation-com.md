---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: santosautomation-com Agentic Access
  operation_count: 17
  slug: santosautomation-com-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Agent Readiness API from santosautomation-com — 2 operation(s) for agent readiness.
  name: santosautomation-com Agent Readiness API
  phrasing_intents:
  - id: auditAgentReadiness
    intent: Assess a website's agent readiness
    question: Is this website discoverable and usable by AI agents?
  - id: remediateAiReadiness
    intent: Generate AI readiness remediation files
    question: How do I generate llms.txt and Organization JSON-LD for a failed agent-readiness layer?
  phrasing_ops: 2
  slug: santosautomation-com-agent-readiness-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Content Extraction API from santosautomation-com — 1 operation(s) for content extraction.
  name: santosautomation-com Content Extraction API
  phrasing_intents:
  - id: extractPageMarkdown
    intent: Extract a page's readable content as Markdown
    question: Can I get the main content of a public page as clean Markdown?
  phrasing_ops: 1
  slug: santosautomation-com-content-extraction-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Deep Page Audit API from santosautomation-com — 3 operation(s) for deep page audit.
  name: santosautomation-com Deep Page Audit API
  phrasing_intents:
  - id: getDeepAuditStatus
    intent: Check a deep audit job's status
    question: Has my deep website audit finished yet?
  - id: getDeepAuditReport
    intent: Get a completed deep audit report
    question: What did the deep audit find about my site?
  - id: cancelDeepAudit
    intent: Cancel a queued deep audit job
    question: Can I cancel a deep audit job that hasn't started?
  phrasing_ops: 3
  slug: santosautomation-com-deep-page-audit-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Deep Website Intelligence API from santosautomation-com — 1 operation(s) for deep website intelligence.
  name: santosautomation-com Deep Website Intelligence API
  phrasing_intents:
  - id: createDeepAudit
    intent: Run a deep Chromium audit of a website
    question: Can I run a full Playwright browser audit of a public page?
  phrasing_ops: 1
  slug: santosautomation-com-deep-website-intelligence-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Feed Parser API from santosautomation-com — 1 operation(s) for feed parser.
  name: santosautomation-com Feed Parser API
  phrasing_intents:
  - id: parseFeed
    intent: Parse a public feed URL into normalized JSON
    question: How do I turn an RSS, Atom or JSON feed into structured JSON?
  phrasing_ops: 1
  slug: santosautomation-com-feed-parser-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Free Tools API from santosautomation-com — 2 operation(s) for free tools.
  name: santosautomation-com Free Tools API
  phrasing_intents:
  - id: getAgentReadyBadge
    intent: Get an Agent-Ready badge for a site
    question: Can I get a shield badge showing a site's Agent Readiness grade?
  - id: verifyReportSignature
    intent: Verify an audit report's signature
    question: How do I check that an audit report was actually signed by Santos?
  phrasing_ops: 2
  slug: santosautomation-com-free-tools-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Link Map API from santosautomation-com — 1 operation(s) for link map.
  name: santosautomation-com Link Map API
  phrasing_intents:
  - id: mapPageLinks
    intent: Map a page's links into categories
    question: How do I find the docs, pricing, API and careers links on a website?
  phrasing_ops: 1
  slug: santosautomation-com-link-map-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Quick Intelligence API from santosautomation-com — 2 operation(s) for quick intelligence.
  name: santosautomation-com Quick Intelligence API
  phrasing_intents:
  - id: auditWebsite
    intent: Run a quick audit of a website
    question: Can I get a quick audit of a website's intelligence score?
  - id: auditWebsiteBatch
    intent: Audit many websites in one batch
    question: Can I audit up to 50 websites in a single batch?
  phrasing_ops: 2
  slug: santosautomation-com-quick-intelligence-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Safe Fetch API from santosautomation-com — 1 operation(s) for safe fetch.
  name: santosautomation-com Safe Fetch API
  phrasing_intents:
  - id: safeFetchUrl
    intent: Fetch a public URL through the safe fetcher
    question: How do I fetch a public website through the hardened safe fetcher?
  phrasing_ops: 1
  slug: santosautomation-com-safe-fetch-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Screenshot & PDF Render API from santosautomation-com — 1 operation(s) for screenshot & pdf render.
  name: santosautomation-com Screenshot & PDF Render API
  phrasing_intents:
  - id: renderScreenshot
    intent: Render a page as a PNG, JPEG or PDF
    question: How do I capture a screenshot of a deployed web page?
  phrasing_ops: 1
  slug: santosautomation-com-screenshot-pdf-render-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Structured Extraction API from santosautomation-com — 1 operation(s) for structured extraction.
  name: santosautomation-com Structured Extraction API
  phrasing_intents:
  - id: extractStructuredData
    intent: Extract structured data from a web page
    question: Can I pull structured data out of a public page with my own JSON Schema?
  phrasing_ops: 1
  slug: santosautomation-com-structured-extraction-api
- baseURL: https://api.santosautomation.com
  baseurl_source: declared
  description: The Summarizer API from santosautomation-com — 1 operation(s) for summarizer.
  name: santosautomation-com Summarizer API
  phrasing_intents:
  - id: summarizePage
    intent: Summarize a public web page
    question: Can I get a concise summary of a public website's content?
  phrasing_ops: 1
  slug: santosautomation-com-summarizer-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/santosautomation-com/capabilities/santosautomation-com-capability-edges.yml
  title: santosautomation-com Business Capability Map
  type: CapabilityMap
  url: capabilities/santosautomation-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/santosautomation-com/agentic-access/santosautomation-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/santosautomation-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/santosautomation-com/rules/santosautomation-com-rules.yml
  title: ''
  type: Spectral
  url: rules/santosautomation-com-rules.yml
- group: design
  href: https://artifacts.apis.io/santosautomation-com/json-ld/santosautomation-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/santosautomation-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/santosautomation-com/vocabulary/santosautomation-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/santosautomation-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/santosautomation-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/santosautomation-com/data-model/santosautomation-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/santosautomation-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/santosautomation-com/changelog/santosautomation-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/santosautomation-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/santosautomation-com/errors/santosautomation-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/santosautomation-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/santosautomation-com/conformance/santosautomation-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/santosautomation-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/santosautomation-com/llms/santosautomation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/santosautomation-com-llms.txt
- group: build
  href: https://artifacts.apis.io/santosautomation-com/mcp/santosautomation-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/santosautomation-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/santosautomation-com/mcp/santosautomation-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/santosautomation-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/santosautomation-com/hosts/santosautomation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/santosautomation-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/santosautomation-com/vendors/santosautomation-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/santosautomation-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.santosautomation.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.santosautomation.com/santos-recorder/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.santosautomation.com/changelog
- group: auth
  href: https://artifacts.apis.io/santosautomation-com/security/santosautomation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/santosautomation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://santosautomation.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.santosautomation.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.santosautomation.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.santosautomation.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.santosautomation.com/ai-website-intelligence
- group: operate
  title: ''
  type: Support
  url: https://www.santosautomation.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.santosautomation.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.santosautomation.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thereal-baitjet
- group: commercial
  href: https://artifacts.apis.io/santosautomation-com/terms/santosautomation-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/santosautomation-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/santosautomation-com/privacy/santosautomation-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/santosautomation-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/santosautomation-com/eligibility/santosautomation-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/santosautomation-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/santosautomation-com/ai-preferences/santosautomation-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/santosautomation-com-ai-preferences.yml
created: '2026-10-31'
description: Santos Automation provides an AI Website Intelligence and Agent Readiness platform that audits any website for discoverability, trustworthiness, accessibility, SEO, security, and compliance. It offers structured JSON evidence, llms.txt, OpenAPI specifications, and tools to help developers integrate AI agents with websites, delivering prioritized fixes and actionable insights.
image: https://www.santosautomation.com/assets/santos-og.png
json_schemas:
- name: AgentReadinessResult
  property_count: 17
  slug: santosautomation-com-agent-readiness-result
- name: WebsiteIntelligence
  property_count: 9
  slug: santosautomation-com-website-intelligence
jsonld:
- class_count: 2
  name: Santosautomation Com Context
  property_count: 22
  slug: santosautomation-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.santosautomation.com.
  name: santosautomation-com MCP Server
  slug: santosautomation-com-mcp-yml
modified: '2026-10-31'
name: santosautomation-com
nav: Providers
network: true
overview: 'santosautomation-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agent Readiness API, Content Extraction API, Deep Page Audit API, and 9 more. Tagged areas include Artificial Intelligence, Automation, Website Intelligence, Agent Readiness, and OpenAPI.


  The santosautomation-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  santosautomation-com''s developer surface includes changelog, documentation, API reference, getting-started guide, support, pricing, and 26 more developer resources.'
plans:
- name: santosautomation-com Plans Pricing
  plan_count: 0
  slug: santosautomation-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: santosautomation-com Rate Limits
  slug: santosautomation-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: santosautomation-com API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: santosautomation-com-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.2
  coverage:
    artifact_dirs: 37
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/santosautomation-com/santosautomation-com-2026-11-03T142713.png
security:
- kind: authentication
  name: santosautomation-com Authentication
  slug: santosautomation-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: santosautomation-com Domain Security
  slug: santosautomation-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 7
skills:
- name: audit-agent-readiness
  slug: santosautomation-com-audit-agent-readiness
  url: https://artifacts.apis.io/santosautomation-com/skills/santosautomation-com-audit-agent-readiness.md
- name: extract-page-markdown
  slug: santosautomation-com-extract-page-markdown
  url: https://artifacts.apis.io/santosautomation-com/skills/santosautomation-com-extract-page-markdown.md
- name: extract-structured-data
  slug: santosautomation-com-extract-structured-data
  url: https://artifacts.apis.io/santosautomation-com/skills/santosautomation-com-extract-structured-data.md
- name: feed-parse
  slug: santosautomation-com-feed-parse
  url: https://artifacts.apis.io/santosautomation-com/skills/santosautomation-com-feed-parse.md
- name: link-map
  slug: santosautomation-com-link-map
  url: https://artifacts.apis.io/santosautomation-com/skills/santosautomation-com-link-map.md
- name: quick-audit
  slug: santosautomation-com-quick-audit
  url: https://artifacts.apis.io/santosautomation-com/skills/santosautomation-com-quick-audit.md
- name: summarize
  slug: santosautomation-com-summarize
  url: https://artifacts.apis.io/santosautomation-com/skills/santosautomation-com-summarize.md
slug: santosautomation-com
tags:
- Artificial Intelligence
- Automation
- Website Intelligence
- Agent Readiness
- OpenAPI
- Security
website: https://santosautomation.com/
---
