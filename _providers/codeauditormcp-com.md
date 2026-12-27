---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server (serverInfo io.github.BenAHammond/code-auditor-mcp 5.4.0) advertised in the official MCP Registry entry io.github.BenAHammond/code-auditor-mcp (v5.0.1+), exposing fou
  name: Code Auditor MCP Server
  slug: code-auditor-mcp-server
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/codeauditormcp-com/plans/codeauditormcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeauditormcp-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/codeauditormcp-com/cli/codeauditormcp-com-cli.yml
  title: ''
  type: CLI
  url: cli/codeauditormcp-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/codeauditormcp-com/changelog/codeauditormcp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codeauditormcp-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/codeauditormcp-com/lifecycle/codeauditormcp-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codeauditormcp-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/codeauditormcp-com/llms/codeauditormcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codeauditormcp-com-llms.txt
- group: build
  href: https://artifacts.apis.io/codeauditormcp-com/mcp/codeauditormcp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codeauditormcp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codeauditormcp-com/mcp/codeauditormcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codeauditormcp-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/codeauditormcp-com/hosts/codeauditormcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codeauditormcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/codeauditormcp-com/vendors/codeauditormcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codeauditormcp-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/codeauditormcp-com/packages/codeauditormcp-com-packages.yml
  title: ''
  type: SDKs
  url: packages/codeauditormcp-com-packages.yml
- group: build
  href: https://artifacts.apis.io/codeauditormcp-com/packages/codeauditormcp-com-packages.yml
  title: ''
  type: Packages
  url: packages/codeauditormcp-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/codeauditormcp-com/security/codeauditormcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeauditormcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codeauditormcp.com/en
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/BenAHammond/code-auditor-mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codeauditormcp.com/en/privacy
- group: other
  title: ''
  type: Email
  url: mailto:hello@codeauditormcp.com
- group: other
  href: https://artifacts.apis.io/codeauditormcp-com/privacy/codeauditormcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codeauditormcp-com-privacy-policy.yml
created: '2026-11-04'
description: 'Code Auditor MCP (footer: "Code Auditor") is a free, open-source, MIT-licensed MCP tool and CLI that audits codebases for performance bugs such as N+1 database queries, hardcoded secrets, missing React useEffect dependencies, module-boundary and architecture violations, CSS design-token drift, and dead code across TypeScript, JavaScript, Go and CSS. It installs via npm (code-auditor-mcp), exposes an agent skill for Claude Code, Cursor, Codex, Gemini CLI, VS Code / Copilot and ZCode, and reports in JSON, SARIF, CSV and HTML. Source is published at github.com/BenAHammond/code-auditor-mcp.'
image: https://www.codeauditormcp.com/en/opengraph-image?85806925c616ec84
json_schemas:
- name: explain_symptom
  property_count: 1
  slug: codeauditormcp-com-explain-symptom-input
- name: get_install_commands
  property_count: 1
  slug: codeauditormcp-com-get-install-commands-input
- name: lookup_rule
  property_count: 1
  slug: codeauditormcp-com-lookup-rule-input
- name: Codeauditormcp Com Mcp Tools List
  property_count: 0
  slug: codeauditormcp-com-mcp-tools-list
- name: request_rule
  property_count: 7
  slug: codeauditormcp-com-request-rule-input
layout: provider
mcp_servers:
- description: Official Code Auditor MCP server. A remote streamable-HTTP endpoint (serverInfo io.github.BenAHammond/code-auditor-mcp) exposes four catalog/help tools; the full auditor ships as the npm stdio package
  name: Code Auditor MCP Server
  slug: code-auditor-mcp-server
modified: '2026-11-04'
name: Code Auditor MCP
nav: Providers
network: true
overview: 'Code Auditor MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Code Analysis, Static Analysis, and Security.


  Code Auditor MCP''s developer surface includes CLI, changelog, and 15 more developer resources.'
plans:
- name: Code Auditor MCP Plans Pricing
  plan_count: 1
  slug: codeauditormcp-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Code Auditor MCP Rate Limits
  slug: codeauditormcp-com-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 21.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Code Auditor MCP Domain Security
  slug: codeauditormcp-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: codeauditormcp-com
tags:
- Company
- MCP
- Code Analysis
- Static Analysis
- Security
- Developer Tools
- Open Source
- AI Agents
website: https://www.codeauditormcp.com/en
---
