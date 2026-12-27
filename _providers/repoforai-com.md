---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://repoforai.com
  baseurl_source: declared
  description: Read-only, keyless, CORS-enabled JSON API over the RepoForAI index of open-source AI repositories on GitHub, served from repoforai.com itself. The developer page documents GET /api/trending (filters c
  name: RepoForAI API
  slug: repoforai-com-api
- description: Read-only remote Model Context Protocol server (Streamable HTTP, protocol 2025-06-18 and 2025-03-26), no API key. The server card served at the endpoint names five tools (get_trending_ai_repos, search
  name: RepoForAI Remote MCP Server
  slug: repoforai-com-mcp
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/repoforai-com/rules/repoforai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/repoforai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/repoforai-com/json-ld/repoforai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/repoforai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/repoforai-com/vocabulary/repoforai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/repoforai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/repoforai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/repoforai-com/data-model/repoforai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/repoforai-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/repoforai-com/changelog/repoforai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/repoforai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/repoforai-com/conventions/repoforai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/repoforai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/repoforai-com/authentication/repoforai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/repoforai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/repoforai-com/lifecycle/repoforai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/repoforai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/repoforai-com/conformance/repoforai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/repoforai-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/repoforai-com/overlays/repoforai-com-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/repoforai-com-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/repoforai-com/llms/repoforai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repoforai-com-llms.txt
- group: build
  href: https://artifacts.apis.io/repoforai-com/mcp/repoforai-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/repoforai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/repoforai-com/mcp/repoforai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/repoforai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/repoforai-com/well-known/repoforai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repoforai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/repoforai-com/hosts/repoforai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/repoforai-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/repoforai-com/integrations/repoforai-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/repoforai-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/repoforai-com/vendors/repoforai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/repoforai-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/repoforai-com/packages/repoforai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/repoforai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/repoforai-com/packages/repoforai-com-packages.yml
  title: ''
  type: Packages
  url: packages/repoforai-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/repoforai-com/security/repoforai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repoforai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repoforai.com
- group: docs
  title: ''
  type: Documentation
  url: https://repoforai.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://repoforai.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/repoforai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repoforai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repoforai.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://repoforai.com/llms.txt
- group: other
  title: ''
  type: APICatalog
  url: https://repoforai.com/.well-known/api-catalog
- group: other
  title: ''
  type: RSSFeed
  url: https://repoforai.com/rss.xml
created: '2026-12-24'
description: RepoForAI (RepoForAI.com) is an independent index of open-source AI repositories on GitHub, refreshed every six hours. It tracks 24-hour and 7-day star velocity, computes Engineering Health Scores, and records SPDX license verdicts for commercial use, with category tracks, curated collections and self-hosted alternatives to proprietary AI products. For developers it publishes a zero-key CORS JSON API (for example /api/trending), raw Markdown repository briefings at /repo/{owner}/{repo}.md, an llms.txt index, a remote HTTP MCP server at https://repoforai.com/mcp, and an MIT-licensed local MCP server on GitHub.
image: https://repoforai.com/og/site.png
jsonld:
- class_count: 2
  name: Repoforai Com Context
  property_count: 5
  slug: repoforai-com-context
layout: provider
mcp_servers:
- description: RepoForAI runs a hosted read-only MCP server over Streamable HTTP at https://repoforai.com/mcp with five directory tools (trending repos, catalog search, Markdown briefings, comparisons, open-source a
  name: RepoForAI MCP servers
  slug: repoforai-mcp-servers
modified: '2026-12-24'
name: RepoForAI
nav: Providers
network: true
overview: 'RepoForAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Artificial Intelligence, GitHub, and Repository Analytics.


  The RepoForAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RepoForAI''s developer surface includes changelog, authentication, documentation, and 27 more developer resources.'
plans:
- name: RepoForAI Plans Pricing
  plan_count: 0
  slug: repoforai-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: RepoForAI Rate Limits
  slug: repoforai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: RepoForAI API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: repoforai-com-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 28.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 15.9
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RepoForAI Authentication
  slug: repoforai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RepoForAI Domain Security
  slug: repoforai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: discover-trending-ai-repos
  slug: repoforai-com-discover-trending-ai-repos
  url: https://artifacts.apis.io/repoforai-com/skills/repoforai-com-discover-trending-ai-repos.md
slug: repoforai-com
tags:
- Company
- Open Source
- Artificial Intelligence
- GitHub
- Repository Analytics
- Software Licensing
- MCP
- Developer Tools
website: https://repoforai.com
---
