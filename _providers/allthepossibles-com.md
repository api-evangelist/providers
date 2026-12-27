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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 24.0
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://designcheck.allthepossibles.com
  baseurl_source: declared
  description: Scores a page, raw HTML/CSS, marketing copy or a code diff for the patterns that make AI-built work read as generic, returning a score, a verdict and findings that each carry a concrete fix.
  name: Design Check API
  slug: designcheck
- baseURL: https://designers.allthepossibles.com
  baseurl_source: declared
  description: Deterministic design and accessibility tools (contrast, touch targets, page and site accessibility audits, design tokens, typography, email and localisation checks, conformance reports) exposed over M
  name: Designers API
  slug: designers
- baseURL: https://preflight.allthepossibles.com
  baseurl_source: declared
  description: Scans a remote MCP server, a page or document, or a VS Code extension before an agent trusts it, flagging unauthenticated transport, capability overreach and prompt-injection patterns, and checks stru
  name: Preflight API
  slug: preflight
- baseURL: https://toolbox.allthepossibles.com
  baseurl_source: declared
  description: 'Small developer tools for shipping with agents: AI-writing tells, MCP manifest token cost and tool-definition lint, AGENTS.md/CLAUDE.md lint, MCP install snippets, AI-crawler robots.txt policy, securi'
  name: Toolbox API
  slug: toolbox
- baseURL: https://pulse.allthepossibles.com
  baseurl_source: declared
  description: Checks a page against Google Core Web Vitals using Chrome UX Report field data, with Pro monitoring of saved URLs and email alerts when a verdict flips.
  name: Pulse API
  slug: pulse
- baseURL: https://verdict.allthepossibles.com
  baseurl_source: declared
  description: 'Model-backed design review tools for agents: experience critique, state matrices, journey maps, copy audits, assumption finding and terminology checks, over MCP or REST.'
  name: Verdict API
  slug: verdict
artifact_total: 47
common:
- group: operate
  href: https://artifacts.apis.io/allthepossibles-com/rate-limits/allthepossibles-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/allthepossibles-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/allthepossibles-com/plans/allthepossibles-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allthepossibles-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allthepossibles-com/rules/allthepossibles-com-rules.yml
  title: ''
  type: Spectral
  url: rules/allthepossibles-com-rules.yml
- group: design
  href: https://artifacts.apis.io/allthepossibles-com/json-ld/allthepossibles-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allthepossibles-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/allthepossibles-com/vocabulary/allthepossibles-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allthepossibles-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/allthepossibles-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/allthepossibles-com/data-model/allthepossibles-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allthepossibles-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/allthepossibles-com/conventions/allthepossibles-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allthepossibles-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://allthepossibles.com/trust
- group: auth
  href: https://artifacts.apis.io/allthepossibles-com/security/allthepossibles-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allthepossibles-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/allthepossibles-com/authentication/allthepossibles-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allthepossibles-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/allthepossibles-com/conformance/allthepossibles-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allthepossibles-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/allthepossibles-com/llms/allthepossibles-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allthepossibles-com-llms.txt
- group: build
  href: https://artifacts.apis.io/allthepossibles-com/mcp/allthepossibles-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/allthepossibles-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/allthepossibles-com/hosts/allthepossibles-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/allthepossibles-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/allthepossibles-com/integrations/allthepossibles-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/allthepossibles-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/allthepossibles-com/vendors/allthepossibles-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/allthepossibles-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://allthepossibles.com/
- group: docs
  title: ''
  type: Documentation
  url: https://allthepossibles.com/guides
- group: company
  title: ''
  type: Blog
  url: https://allthepossibles.com/notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/johnhowrey
- group: operate
  title: ''
  type: Support
  url: https://allthepossibles.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allthepossibles.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allthepossibles.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://allthepossibles.com/shop
- group: other
  title: ''
  type: Subprocessors
  url: https://allthepossibles.com/trust
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://allthepossibles.com/privacy
- group: auth
  href: https://artifacts.apis.io/allthepossibles-com/security/allthepossibles-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/allthepossibles-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/allthepossibles-com/security/allthepossibles-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allthepossibles-com-domain-security.yml
created: '2026-12-24'
description: 'All the Possibles is a small studio that builds checks that agents and people run on their work before it ships: MCP server security scanning (Preflight), AI-generic design critique (Design Check), deterministic design and accessibility tools (Designers), small developer tools for shipping with agents (Toolbox), real Core Web Vitals field data (Pulse) and model-backed design review (Verdict). Each product is served as a remote Streamable HTTP MCP server and as a REST API on its own subdomain, free without a key at a per-IP rate limit, with paid Basic and Pro keys sent as Bearer tokens. The studio also sells fixed-price services such as MCP server reviews, accessibility conformance reports and page speed work.'
image: https://allthepossibles.com/og/studio.png
json_schemas:
- name: GetApiStatsResponse
  property_count: 3
  slug: allthepossibles-com-get-api-stats-response
- name: GetApiToolsResponse
  property_count: 1
  slug: allthepossibles-com-get-api-tools-response
- name: GetStatusResponse
  property_count: 1
  slug: allthepossibles-com-get-status-response
- name: PostApiAgentMdLintRequest
  property_count: 2
  slug: allthepossibles-com-post-api-agent-md-lint-request
- name: PostApiCheckOutputRequest
  property_count: 2
  slug: allthepossibles-com-post-api-check-output-request
- name: PostApiCheckRequest
  property_count: 1
  slug: allthepossibles-com-post-api-check-request
- name: PostApiCheckResponse
  property_count: 1
  slug: allthepossibles-com-post-api-check-response
- name: PostApiClientsRequest
  property_count: 2
  slug: allthepossibles-com-post-api-clients-request
- name: PostApiContrastRequest
  property_count: 4
  slug: allthepossibles-com-post-api-contrast-request
- name: PostApiCritiquePlanRequest
  property_count: 3
  slug: allthepossibles-com-post-api-critique-plan-request
- name: PostApiCronRequest
  property_count: 2
  slug: allthepossibles-com-post-api-cron-request
- name: PostApiDoctorRequest
  property_count: 3
  slug: allthepossibles-com-post-api-doctor-request
- name: PostApiEnvExampleRequest
  property_count: 1
  slug: allthepossibles-com-post-api-env-example-request
- name: PostApiFindAssumptionsRequest
  property_count: 1
  slug: allthepossibles-com-post-api-find-assumptions-request
- name: PostApiFindAssumptionsResponse
  property_count: 1
  slug: allthepossibles-com-post-api-find-assumptions-response
- name: PostApiHeuristicReportRequest
  property_count: 3
  slug: allthepossibles-com-post-api-heuristic-report-request
- name: PostApiHeuristicsRequest
  property_count: 2
  slug: allthepossibles-com-post-api-heuristics-request
- name: PostApiJwtRequest
  property_count: 1
  slug: allthepossibles-com-post-api-jwt-request
- name: PostApiMcpInstallRequest
  property_count: 2
  slug: allthepossibles-com-post-api-mcp-install-request
- name: PostApiScanContentRequest
  property_count: 1
  slug: allthepossibles-com-post-api-scan-content-request
- name: PostApiScanExtensionRequest
  property_count: 1
  slug: allthepossibles-com-post-api-scan-extension-request
- name: PostApiScanRequest
  property_count: 1
  slug: allthepossibles-com-post-api-scan-request
- name: PostApiSitemapRequest
  property_count: 2
  slug: allthepossibles-com-post-api-sitemap-request
- name: PostApiUsabilityStatsRequest
  property_count: 2
  slug: allthepossibles-com-post-api-usability-stats-request
jsonld:
- class_count: 41
  name: Allthepossibles Com Context
  property_count: 38
  slug: allthepossibles-com-context
layout: provider
mcp_servers:
- description: ''
  name: Design Check MCP server (remote)
  slug: design-check-mcp-server-remote
- description: ''
  name: Designers MCP server (remote)
  slug: designers-mcp-server-remote
- description: ''
  name: Preflight MCP server (remote)
  slug: preflight-mcp-server-remote
- description: ''
  name: Toolbox MCP server (remote)
  slug: toolbox-mcp-server-remote
- description: ''
  name: Pulse MCP server (remote)
  slug: pulse-mcp-server-remote
- description: ''
  name: Verdict MCP server (remote)
  slug: verdict-mcp-server-remote
modified: '2026-12-24'
name: All the Possibles
nav: Providers
network: true
overview: 'All the Possibles is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Design Check API, Designers API, Preflight API, and 3 more. Tagged areas include Company, MCP, Accessibility, Design, and Developer Tools.


  The All the Possibles catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  All the Possibles'' developer surface includes authentication, documentation, engineering blog, support, pricing, and 24 more developer resources.'
plans:
- name: All the Possibles Plans Pricing
  plan_count: 3
  slug: allthepossibles-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: All the Possibles Rate Limits
  slug: allthepossibles-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: All the Possibles API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: allthepossibles-com-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.02
      facet: regulatory
      mean: 15.1
      score: 41.9
      weight: 0.15
    base: 41.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.85
  coverage:
    artifact_dirs: 21
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 34.9
    discoverability: 80.0
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: All the Possibles Authentication
  slug: allthepossibles-com-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: All the Possibles Domain Security
  slug: allthepossibles-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: All the Possibles Vulnerability Disclosure
  slug: allthepossibles-com-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: All the Possibles Trust Center
  slug: allthepossibles-com-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: check-core-web-vitals
  slug: allthepossibles-com-check-core-web-vitals
  url: https://artifacts.apis.io/allthepossibles-com/skills/allthepossibles-com-check-core-web-vitals.md
- name: check-design-before-shipping
  slug: allthepossibles-com-check-design-before-shipping
  url: https://artifacts.apis.io/allthepossibles-com/skills/allthepossibles-com-check-design-before-shipping.md
- name: scan-mcp-server-before-trusting
  slug: allthepossibles-com-scan-mcp-server-before-trusting
  url: https://artifacts.apis.io/allthepossibles-com/skills/allthepossibles-com-scan-mcp-server-before-trusting.md
slug: allthepossibles-com
tags:
- Company
- MCP
- Accessibility
- Design
- Developer Tools
- Security
- Web Performance
- AI Agents
website: https://allthepossibles.com/
---
