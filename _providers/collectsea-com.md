---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CollectSEA Agentic Access
  operation_count: 11
  slug: collectsea-com-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing CollectSEA failure-precedent analysis tools to AI coding agents.
  name: CollectSEA MCP Server
  slug: collectsea-mcp-server
- baseURL: https://collectsea.com
  baseurl_source: declared
  description: The Analyze API from CollectSEA — 1 operation(s) for analyze.
  name: CollectSEA Analyze API
  slug: collectsea-com-analyze-api
- baseURL: https://collectsea.com
  baseurl_source: declared
  description: The App Context API from CollectSEA — 1 operation(s) for app context.
  name: CollectSEA App Context API
  slug: collectsea-com-app-context-api
- baseURL: https://collectsea.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Benchmark API from CollectSEA — 1 operation(s) for benchmark.
  name: CollectSEA Benchmark API
  slug: collectsea-com-benchmark-api
- baseURL: https://collectsea.com
  baseurl_source: declared
  description: The Feedback API from CollectSEA — 1 operation(s) for feedback.
  name: CollectSEA Feedback API
  slug: collectsea-com-feedback-api
- baseURL: https://collectsea.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Frameworks API from CollectSEA — 1 operation(s) for frameworks.
  name: CollectSEA Frameworks API
  slug: collectsea-com-frameworks-api
- baseURL: https://collectsea.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from CollectSEA — 1 operation(s) for health.
  name: CollectSEA Health API
  slug: collectsea-com-health-api
- baseURL: https://collectsea.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Impact API from CollectSEA — 1 operation(s) for impact.
  name: CollectSEA Impact API
  slug: collectsea-com-impact-api
- baseURL: https://collectsea.com
  baseurl_source: declared
  description: The Incidents API from CollectSEA — 2 operation(s) for incidents.
  name: CollectSEA Incidents API
  slug: collectsea-com-incidents-api
- baseURL: https://collectsea.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Patterns API from CollectSEA — 1 operation(s) for patterns.
  name: CollectSEA Patterns API
  slug: collectsea-com-patterns-api
- baseURL: https://collectsea.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from CollectSEA — 1 operation(s) for stats.
  name: CollectSEA Stats API
  slug: collectsea-com-stats-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/collectsea-com/agentic-access/collectsea-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/collectsea-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/collectsea-com/rate-limits/collectsea-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/collectsea-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/collectsea-com/plans/collectsea-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/collectsea-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/collectsea-com/rules/collectsea-com-rules.yml
  title: ''
  type: Spectral
  url: rules/collectsea-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/collectsea-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/collectsea-com/changelog/collectsea-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/collectsea-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/collectsea-com/conventions/collectsea-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/collectsea-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/collectsea-com/lifecycle/collectsea-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/collectsea-com-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://collectsea.com/api/health
- group: design
  href: https://artifacts.apis.io/collectsea-com/lifecycle/collectsea-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/collectsea-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/collectsea-com/errors/collectsea-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/collectsea-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/collectsea-com/conformance/collectsea-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collectsea-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/collectsea-com/overlays/collectsea-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/collectsea-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/collectsea-com/llms/collectsea-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collectsea-com-llms.txt
- group: build
  href: https://artifacts.apis.io/collectsea-com/mcp/collectsea-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/collectsea-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/collectsea-com/mcp/collectsea-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/collectsea-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/collectsea-com/hosts/collectsea-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collectsea-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/collectsea-com/integrations/collectsea-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/collectsea-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/collectsea-com/vendors/collectsea-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collectsea-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kelvin-ling
- group: auth
  href: https://artifacts.apis.io/collectsea-com/security/collectsea-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collectsea-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://collectsea.com/
- group: docs
  title: ''
  type: Documentation
  url: https://collectsea.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://collectsea.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://collectsea.com/changelog
created: '2026-11-04'
description: CollectSEA (Collective Software Engineering Analogues) matches a planned design or an existing software or AI application to documented real-world failures (outages, security breaches and AI-agent incidents drawn from postmortems, SEC filings, court records and security advisories) and returns source-linked precedents, failure patterns and engineering safeguards for engineers and AI coding agents. It is offered free as a website, a REST API (POST /api/analyze, documented with an OpenAPI schema), a remote Streamable HTTP MCP server and an open CC BY 4.0 dataset.
image: https://collectsea.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at collectsea.com; 6 tools listed.
  name: CollectSEA MCP Server
  slug: collectsea
modified: '2026-11-04'
name: CollectSEA
nav: Providers
network: true
overview: 'CollectSEA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Analyze API, App Context API, Benchmark API, and 8 more. Tagged areas include Company, Software Reliability, Security, Incident Analysis, and AI Agents.


  The CollectSEA catalog on APIs.io includes 1 Spectral governance ruleset.


  CollectSEA''s developer surface includes changelog, documentation, API reference, and 22 more developer resources.'
plans:
- name: CollectSEA Plans Pricing
  plan_count: 1
  slug: collectsea-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: CollectSEA Rate Limits
  slug: collectsea-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: CollectSEA API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: collectsea-com-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.3
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CollectSEA Authentication
  slug: collectsea-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CollectSEA Domain Security
  slug: collectsea-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: analyze-an-existing-github-app
  slug: collectsea-com-analyze-an-existing-github-app
  url: https://artifacts.apis.io/collectsea-com/skills/collectsea-com-analyze-an-existing-github-app.md
- name: browse-the-incident-corpus
  slug: collectsea-com-browse-the-incident-corpus
  url: https://artifacts.apis.io/collectsea-com/skills/collectsea-com-browse-the-incident-corpus.md
- name: find-failure-precedents-for-a-design
  slug: collectsea-com-find-failure-precedents-for-a-design
  url: https://artifacts.apis.io/collectsea-com/skills/collectsea-com-find-failure-precedents-for-a-design.md
slug: collectsea-com
tags:
- Company
- Software Reliability
- Security
- Incident Analysis
- AI Agents
- Secure By Design
- MCP
- Open Data
website: https://collectsea.com/
---
