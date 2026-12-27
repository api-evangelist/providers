---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ToolScout Agentic Access
  operation_count: 11
  slug: trytoolscout-org-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- baseURL: https://trytoolscout.org
  baseurl_source: declared
  description: The Distribution API from ToolScout — 3 operation(s) for distribution.
  name: ToolScout Distribution API
  slug: trytoolscout-org-distribution-api
- baseURL: https://trytoolscout.org
  baseurl_source: declared
  description: The Embed API from ToolScout — 5 operation(s) for embed.
  name: ToolScout Embed API
  slug: trytoolscout-org-embed-api
- baseURL: https://trytoolscout.org
  baseurl_source: declared
  description: The Recommend API from ToolScout — 1 operation(s) for recommend.
  name: ToolScout Recommend API
  slug: trytoolscout-org-recommend-api
- baseURL: https://trytoolscout.org
  baseurl_source: declared
  description: The .well Known API from ToolScout — 1 operation(s) for .well known.
  name: ToolScout .well Known API
  slug: trytoolscout-org-well-known-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/trytoolscout-org/agentic-access/trytoolscout-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trytoolscout-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trytoolscout-org/rules/trytoolscout-org-rules.yml
  title: ''
  type: Spectral
  url: rules/trytoolscout-org-rules.yml
- group: agent
  href: https://artifacts.apis.io/trytoolscout-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trytoolscout-org/errors/trytoolscout-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trytoolscout-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trytoolscout-org/conformance/trytoolscout-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trytoolscout-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trytoolscout-org/llms/trytoolscout-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trytoolscout-org-llms.txt
- group: other
  href: https://artifacts.apis.io/trytoolscout-org/a2a/trytoolscout-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trytoolscout-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/trytoolscout-org/mcp/trytoolscout-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trytoolscout-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trytoolscout-org/well-known/trytoolscout-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trytoolscout-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/trytoolscout-org/hosts/trytoolscout-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trytoolscout-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/trytoolscout-org/vendors/trytoolscout-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trytoolscout-org-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://trytoolscout.org/news/chatgpt-images-2-5
- group: operate
  title: ''
  type: ChangeLog
  url: https://trytoolscout.org/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://trytoolscout.org/news/github-ai-scan-codeql-setup
- group: auth
  href: https://artifacts.apis.io/trytoolscout-org/security/trytoolscout-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trytoolscout-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trytoolscout.org/
- group: docs
  title: ''
  type: Documentation
  url: https://trytoolscout.org/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trytoolscout.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trytoolscout.org/terms
created: '2026-11-27'
description: ToolScout is a platform that helps users find the right software by providing independent, fact‑based rankings and detailed guides. It aggregates data from vendor pages, applies transparent rules, and presents recommendations without vendor influence. Users can compare tools across categories such as CRM, project management, AI coding, and email marketing, with pricing information read directly from the vendors. The service emphasizes privacy, storing no request text, and offers a free tier for basic use.
image: https://trytoolscout.org/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at trytoolscout.org.
  name: ToolScout MCP Server
  slug: trytoolscout-org-mcp-yml
modified: '2026-11-27'
name: ToolScout
nav: Providers
network: true
overview: 'ToolScout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Distribution API, Embed API, Recommend API, and 1 more. Tagged areas include Software, Recommendations, Comparison, Software-as-a-Service, and Open Source.


  The ToolScout catalog on APIs.io includes 1 Spectral governance ruleset.


  ToolScout''s developer surface includes changelog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: ToolScout API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: trytoolscout-org-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 45.7
    developer_ergonomics: 22.7
    discoverability: 93.3
    operational_transparency: 14.3
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ToolScout Domain Security
  slug: trytoolscout-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: trytoolscout-org-embed-toolscout
  slug: trytoolscout-org-embed-toolscout
  url: https://artifacts.apis.io/trytoolscout-org/skills/trytoolscout-org-embed-toolscout.md
slug: trytoolscout-org
tags:
- Software
- Recommendations
- Comparison
- Software-as-a-Service
- Open Source
website: https://trytoolscout.org/
---
