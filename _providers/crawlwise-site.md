---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Crawlwise Agentic Access
  operation_count: 17
  slug: crawlwise-site-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- description: Remote MCP server documented at crawlwise.site/docs/mcp for running Crawlwise audits from Claude Code, Cursor, Codex and other agents; the endpoint https://crawlwise.site/mcp answers 401 anonymously (
  name: Crawlwise MCP Server
  slug: crawlwise-mcp
- baseURL: https://crawlwise.site
  baseurl_source: declared
  description: The Audits API from Crawlwise — 2 operation(s) for audits.
  name: Crawlwise Audits API
  slug: crawlwise-site-audits-api
- baseURL: https://crawlwise.site
  baseurl_source: declared
  description: The Crawls API from Crawlwise — 4 operation(s) for crawls.
  name: Crawlwise Crawls API
  slug: crawlwise-site-crawls-api
- baseURL: https://crawlwise.site
  baseurl_source: declared
  description: The Credits API from Crawlwise — 1 operation(s) for credits.
  name: Crawlwise Credits API
  slug: crawlwise-site-credits-api
- baseURL: https://crawlwise.site
  baseurl_source: declared
  description: The Estimate API from Crawlwise — 1 operation(s) for estimate.
  name: Crawlwise Estimate API
  slug: crawlwise-site-estimate-api
- baseURL: https://crawlwise.site
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from Crawlwise — 1 operation(s) for openapi.json.
  name: Crawlwise Openapi.json API
  slug: crawlwise-site-openapi-json-api
- baseURL: https://crawlwise.site
  baseurl_source: declared
  description: The Sites API from Crawlwise — 2 operation(s) for sites.
  name: Crawlwise Sites API
  slug: crawlwise-site-sites-api
- baseURL: https://crawlwise.site
  baseurl_source: declared
  description: The Tools API from Crawlwise — 3 operation(s) for tools.
  name: Crawlwise Tools API
  slug: crawlwise-site-tools-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/crawlwise-site/capabilities/crawlwise-site-capability-edges.yml
  title: Crawlwise Business Capability Map
  type: CapabilityMap
  url: capabilities/crawlwise-site-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/crawlwise-site/integrations/crawlwise-site-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crawlwise-site-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/crawlwise-site/agentic-access/crawlwise-site-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crawlwise-site-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/crawlwise-site/rate-limits/crawlwise-site-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlwise-site-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawlwise-site/plans/crawlwise-site-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlwise-site-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crawlwise-site/rules/crawlwise-site-rules.yml
  title: ''
  type: Spectral
  url: rules/crawlwise-site-rules.yml
- group: design
  href: https://artifacts.apis.io/crawlwise-site/json-ld/crawlwise-site-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crawlwise-site-context.jsonld
- group: design
  href: https://artifacts.apis.io/crawlwise-site/vocabulary/crawlwise-site-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crawlwise-site-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crawlwise-site/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crawlwise-site/data-model/crawlwise-site-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crawlwise-site-data-model.yml
- group: build
  href: https://artifacts.apis.io/crawlwise-site/cli/crawlwise-site-cli.yml
  title: ''
  type: CLI
  url: cli/crawlwise-site-cli.yml
- group: operate
  href: https://artifacts.apis.io/crawlwise-site/changelog/crawlwise-site-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crawlwise-site-changelog.yml
- group: design
  href: https://artifacts.apis.io/crawlwise-site/conventions/crawlwise-site-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawlwise-site-conventions.yml
- group: design
  href: https://artifacts.apis.io/crawlwise-site/lifecycle/crawlwise-site-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawlwise-site-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawlwise-site/errors/crawlwise-site-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawlwise-site-error-codes.yml
- group: design
  href: https://artifacts.apis.io/crawlwise-site/errors/crawlwise-site-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawlwise-site-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crawlwise-site/conformance/crawlwise-site-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawlwise-site-conformance.yml
- group: other
  href: https://artifacts.apis.io/crawlwise-site/overlays/crawlwise-site-operationids-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crawlwise-site-operationids-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crawlwise-site/llms/crawlwise-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlwise-site-llms.txt
- group: build
  href: https://artifacts.apis.io/crawlwise-site/mcp/crawlwise-site-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crawlwise-site-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crawlwise-site/well-known/crawlwise-site-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crawlwise-site-well-known.yml
- group: other
  href: https://artifacts.apis.io/crawlwise-site/hosts/crawlwise-site-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crawlwise-site-hosts.yml
- group: other
  href: https://artifacts.apis.io/crawlwise-site/vendors/crawlwise-site-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crawlwise-site-vendors.yml
- group: build
  href: https://artifacts.apis.io/crawlwise-site/packages/crawlwise-site-packages.yml
  title: ''
  type: SDKs
  url: packages/crawlwise-site-packages.yml
- group: build
  href: https://artifacts.apis.io/crawlwise-site/packages/crawlwise-site-packages.yml
  title: ''
  type: Packages
  url: packages/crawlwise-site-packages.yml
- group: auth
  href: https://artifacts.apis.io/crawlwise-site/authentication/crawlwise-site-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlwise-site-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crawlwise-site/security/crawlwise-site-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlwise-site-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawlwise.site/
- group: docs
  title: ''
  type: Documentation
  url: https://crawlwise.site/guides
- group: docs
  title: ''
  type: APIReference
  url: https://crawlwise.site/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://crawlwise.site/guides/getting-started
- group: build
  title: ''
  type: Integrations
  url: https://crawlwise.site/integrations
- group: agent
  title: ''
  type: MCPServer
  url: https://crawlwise.site/docs/mcp
- group: operate
  title: ''
  type: Support
  url: https://crawlwise.site/contact
- group: company
  title: ''
  type: Blog
  url: https://crawlwise.site/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://crawlwise.site/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://crawlwise.site/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://crawlwise.site/status
- group: commercial
  title: ''
  type: Pricing
  url: https://crawlwise.site/plans
- group: start
  title: ''
  type: Login
  url: https://crawlwise.site/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crawlwise.site/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crawlwise.site/privacy
- group: commercial
  href: https://artifacts.apis.io/crawlwise-site/terms/crawlwise-site-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crawlwise-site-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crawlwise-site/privacy/crawlwise-site-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crawlwise-site-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crawlwise-site/eligibility/crawlwise-site-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crawlwise-site-eligibility.yml
created: '2026-11-04'
description: Crawlwise (crawlwise.site) is an SEO audit tool and AI crawler checker. Paste a URL and it reads the page the way Google and AI crawlers such as GPTBot and ClaudeBot do, tests mobile speed, and reports each finding with the measured value and the check that judged it, then can monitor sites and email when something changes. For developers it publishes a REST SEO audit API, an MCP server, and integrations for Claude Code, Cursor, Codex and a GitHub Action.
image: https://crawlwise.site/og.png
json_schemas:
- name: Audit
  property_count: 6
  slug: crawlwise-site-audit
- name: AuditSummary
  property_count: 4
  slug: crawlwise-site-audit-summary
- name: Crawl
  property_count: 5
  slug: crawlwise-site-crawl
- name: Estimate
  property_count: 10
  slug: crawlwise-site-estimate
- name: JobStarted
  property_count: 3
  slug: crawlwise-site-job-started
- name: Site
  property_count: 6
  slug: crawlwise-site-site
jsonld:
- class_count: 9
  name: Crawlwise Site Context
  property_count: 31
  slug: crawlwise-site-context
layout: provider
mcp_servers:
- description: ''
  name: Crawlwise MCP Server
  slug: mcp
modified: '2026-11-04'
name: Crawlwise
nav: Providers
network: true
overview: 'Crawlwise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Audits API, Crawls API, Credits API, and 5 more. Tagged areas include Company, SEO, SEO Audit, AI Crawlers, and Web Crawling.


  The Crawlwise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Crawlwise''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Crawlwise Plans Pricing
  plan_count: 4
  slug: crawlwise-site-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Crawlwise Rate Limits
  slug: crawlwise-site-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Crawlwise API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 5
  slug: crawlwise-site-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.54
  coverage:
    artifact_dirs: 34
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Crawlwise Authentication
  slug: crawlwise-site-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Crawlwise Domain Security
  slug: crawlwise-site-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: audit-a-page
  slug: crawlwise-site-audit-a-page
  url: https://artifacts.apis.io/crawlwise-site/skills/crawlwise-site-audit-a-page.md
- name: check-ai-readiness
  slug: crawlwise-site-check-ai-readiness
  url: https://artifacts.apis.io/crawlwise-site/skills/crawlwise-site-check-ai-readiness.md
- name: crawl-a-site
  slug: crawlwise-site-crawl-a-site
  url: https://artifacts.apis.io/crawlwise-site/skills/crawlwise-site-crawl-a-site.md
- name: crawlwise
  slug: crawlwise-site-crawlwise-provider-skill
  url: https://artifacts.apis.io/crawlwise-site/skills/crawlwise-site-crawlwise-provider-skill.md
slug: crawlwise-site
tags:
- Company
- SEO
- SEO Audit
- AI Crawlers
- Web Crawling
- Site Monitoring
- MCP
- Developer Tools
website: https://crawlwise.site/
---
