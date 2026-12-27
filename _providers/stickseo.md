---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: StickSEO Agentic Access
  operation_count: 2
  slug: stickseo-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://stickseo.com
  baseurl_source: declared
  description: The Report API from StickSEO, for report.
  name: StickSEO Report API
  slug: stickseo-report-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/stickseo/capabilities/stickseo-capability-edges.yml
  title: StickSEO Business Capability Map
  type: CapabilityMap
  url: capabilities/stickseo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stickseo/agentic-access/stickseo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stickseo-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stickseo/plans/stickseo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stickseo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stickseo/rules/stickseo-rules.yml
  title: ''
  type: Spectral
  url: rules/stickseo-rules.yml
- group: agent
  href: https://artifacts.apis.io/stickseo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stickseo/errors/stickseo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stickseo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stickseo/conformance/stickseo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stickseo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stickseo/llms/stickseo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stickseo-llms.txt
- group: build
  href: https://artifacts.apis.io/stickseo/mcp/stickseo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/stickseo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/stickseo/mcp/stickseo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stickseo-mcp.yml
- group: other
  href: https://artifacts.apis.io/stickseo/hosts/stickseo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stickseo-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stickseo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stickseo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://stickseo.com/pricing
- group: start
  title: ''
  type: Login
  url: https://stickseo.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://stickseo.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/stickseo/security/stickseo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stickseo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stickseo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stickseo.com/openapi.json
created: '2026-12-04'
description: StickSEO provides a free SEO checker and AI visibility tool that audits any website, delivering a score out of 100, site audit, page speed analysis, backlink overview, and AI‑generated fix files. Users can retrieve detailed reports via the OpenAPI endpoint, and the service also offers an MCP streaming API for real‑time data. The platform emphasizes privacy, supports bulk checks, and includes a downloadable PDF report.
image: https://stickseo.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at stickseo.com.
  name: StickSEO MCP Server
  slug: stickseo-mcp-yml
modified: '2026-12-04'
name: StickSEO
nav: Providers
network: true
overview: 'StickSEO publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Report API. Tagged areas include Company, SEO, Artificial Intelligence, Site Audit, and Analytics.


  The StickSEO catalog on APIs.io includes 1 Spectral governance ruleset.


  StickSEO''s developer surface includes pricing, API reference, documentation, and 16 more developer resources.'
plans:
- name: StickSEO Plans Pricing
  plan_count: 6
  slug: stickseo-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: StickSEO API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: stickseo-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 38.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 22.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: StickSEO Domain Security
  slug: stickseo-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: domain-report
  slug: stickseo-domain-report
  url: https://artifacts.apis.io/stickseo/skills/stickseo-domain-report.md
slug: stickseo
tags:
- Company
- SEO
- Artificial Intelligence
- Site Audit
- Analytics
website: https://stickseo.com/
---
