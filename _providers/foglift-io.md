---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Foglift Agentic Access
  operation_count: 18
  slug: foglift-io-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server at https://foglift.io/api/mcp (also served from mcp.foglift.io) and the foglift-mcp npm package, exposing Foglift scans, AI Visibility checks, recommendations, ref
  name: Foglift MCP Server
  slug: foglift-mcp-server
- baseURL: https://foglift.io
  baseurl_source: declared
  description: The AI Visibility API from Foglift, for ai visibility.
  name: Foglift AI Visibility API
  slug: foglift-io-ai-visibility-api
- baseURL: https://foglift.io
  baseurl_source: declared
  description: The Prompts API from Foglift, for prompts.
  name: Foglift Prompts API
  slug: foglift-io-prompts-api
- baseURL: https://foglift.io
  baseurl_source: declared
  description: The Sensor API from Foglift, for sensor.
  name: Foglift Sensor API
  slug: foglift-io-sensor-api
- baseURL: https://foglift.io
  baseurl_source: declared
  description: The Technical Audit API from Foglift, for technical audit.
  name: Foglift Technical Audit API
  slug: foglift-io-technical-audit-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/foglift-io/agentic-access/foglift-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foglift-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/foglift-io/rate-limits/foglift-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foglift-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/foglift-io/plans/foglift-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foglift-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foglift-io/rules/foglift-io-rules.yml
  title: ''
  type: Spectral
  url: rules/foglift-io-rules.yml
- group: design
  href: https://artifacts.apis.io/foglift-io/json-ld/foglift-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foglift-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/foglift-io/vocabulary/foglift-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foglift-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/foglift-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/foglift-io/data-model/foglift-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foglift-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/foglift-io/cli/foglift-io-cli.yml
  title: ''
  type: CLI
  url: cli/foglift-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/foglift-io/changelog/foglift-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/foglift-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/foglift-io/conventions/foglift-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/foglift-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/foglift-io/conventions/foglift-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/foglift-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/foglift-io/sandbox/foglift-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/foglift-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://foglift.io/security
- group: design
  href: https://artifacts.apis.io/foglift-io/lifecycle/foglift-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/foglift-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/foglift-io/errors/foglift-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/foglift-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/foglift-io/errors/foglift-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/foglift-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/foglift-io/conformance/foglift-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foglift-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/foglift-io/overlays/foglift-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/foglift-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/foglift-io/llms/foglift-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foglift-io-llms.txt
- group: build
  href: https://artifacts.apis.io/foglift-io/mcp/foglift-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/foglift-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/foglift-io/mcp/foglift-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foglift-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/foglift-io/well-known/foglift-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foglift-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/foglift-io/hosts/foglift-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/foglift-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/foglift-io/integrations/foglift-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/foglift-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/foglift-io/vendors/foglift-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/foglift-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/foglift-io/packages/foglift-io-packages.yml
  title: ''
  type: SDKs
  url: packages/foglift-io-packages.yml
- group: build
  href: https://artifacts.apis.io/foglift-io/packages/foglift-io-packages.yml
  title: ''
  type: Packages
  url: packages/foglift-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://foglift.io/docs/ai-assistant-setup
- group: auth
  href: https://artifacts.apis.io/foglift-io/authentication/foglift-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foglift-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://foglift.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://foglift.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://foglift.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://foglift.io/docs
- group: company
  title: ''
  type: Blog
  url: https://foglift.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://foglift.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://foglift.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://foglift.io/trial?plan=launch
- group: start
  title: ''
  type: Login
  url: https://foglift.io/login
- group: operate
  title: ''
  type: Support
  url: https://foglift.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://foglift.io/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://foglift.io/status
- group: auth
  title: ''
  type: Security
  url: https://foglift.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foglift.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foglift.io/privacy
- group: auth
  href: https://artifacts.apis.io/foglift-io/security/foglift-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/foglift-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/foglift-io/security/foglift-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foglift-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foglift-io/security/foglift-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foglift-io-domain-security.yml
created: '2026-12-25'
description: Foglift (foglift.io) is an AI search visibility platform. It runs a free technical audit of a website for answer-engine and generative-engine optimization (AEO/GEO), then monitors brand mentions and citations across ChatGPT, Claude, Perplexity, Gemini and Google AI Overviews, with Google Search Console integration. Developers can reach the platform through a documented API, a CLI, an MCP server and webhooks, as described in its developer hub and API docs.
image: https://foglift.io/api/og
json_schemas:
- name: HistoryResponse
  property_count: 8
  slug: foglift-io-history-response
- name: MonitorResponse
  property_count: 7
  slug: foglift-io-monitor-response
- name: ScanResponse
  property_count: 10
  slug: foglift-io-scan-response
- name: SensorIngestResponse
  property_count: 11
  slug: foglift-io-sensor-ingest-response
- name: SentimentResponse
  property_count: 12
  slug: foglift-io-sentiment-response
- name: SitemapScanResponse
  property_count: 8
  slug: foglift-io-sitemap-scan-response
jsonld:
- class_count: 32
  name: Foglift Io Context
  property_count: 125
  slug: foglift-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at foglift.io requiring OAuth; 30 tools listed.
  name: Foglift MCP Server
  slug: foglift-mcp-server
modified: '2026-12-25'
name: Foglift
nav: Providers
network: true
overview: 'Foglift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including AI Visibility API, Prompts API, Sensor API, and 2 more. Tagged areas include Company, AI Search Visibility, Generative Engine Optimization, Answer Engine Optimization, and SEO.


  The Foglift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Foglift''s developer surface includes CLI, changelog, sandbox, getting-started guide, authentication, documentation, API reference, and 41 more developer resources.'
plans:
- name: Foglift Plans Pricing
  plan_count: 3
  slug: foglift-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 9
  name: Foglift Rate Limits
  slug: foglift-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Foglift API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 5
    warn: 5
  slug: foglift-io-rules
score:
  band: exemplar
  composite: 73.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.21
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Foglift Authentication
  slug: foglift-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Foglift Domain Security
  slug: foglift-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Foglift Vulnerability Disclosure
  slug: foglift-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Foglift Trust Center
  slug: foglift-io-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 5
skills:
- name: brand-visibility-report
  slug: foglift-io-brand-visibility-report
  url: https://artifacts.apis.io/foglift-io/skills/foglift-io-brand-visibility-report.md
- name: install-and-verify-sensor
  slug: foglift-io-install-and-verify-sensor
  url: https://artifacts.apis.io/foglift-io/skills/foglift-io-install-and-verify-sensor.md
- name: manage-monitoring-prompts
  slug: foglift-io-manage-monitoring-prompts
  url: https://artifacts.apis.io/foglift-io/skills/foglift-io-manage-monitoring-prompts.md
- name: run-ai-visibility-check
  slug: foglift-io-run-ai-visibility-check
  url: https://artifacts.apis.io/foglift-io/skills/foglift-io-run-ai-visibility-check.md
- name: scan-and-fix-technical-audit
  slug: foglift-io-scan-and-fix-technical-audit
  url: https://artifacts.apis.io/foglift-io/skills/foglift-io-scan-and-fix-technical-audit.md
slug: foglift-io
tags:
- Company
- AI Search Visibility
- Generative Engine Optimization
- Answer Engine Optimization
- SEO
- Brand Monitoring
- Google Search Console
- MCP
website: https://foglift.io/
---
