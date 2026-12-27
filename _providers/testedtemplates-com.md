---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote MCP endpoint (JSON-RPC over HTTP POST) that lists the local ops-guardrails checks for sudoers, systemd, sshd, ufw and secret leaks, sample findings, the local install file and product li
  name: Ops Guardrails MCP Directory Endpoint
  slug: ops-guardrails-mcp-directory
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/testedtemplates-com/plans/testedtemplates-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testedtemplates-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/testedtemplates-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/testedtemplates-com/cli/testedtemplates-com-cli.yml
  title: ''
  type: CLI
  url: cli/testedtemplates-com-cli.yml
- group: design
  href: https://artifacts.apis.io/testedtemplates-com/conventions/testedtemplates-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/testedtemplates-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/testedtemplates-com/authentication/testedtemplates-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/testedtemplates-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/testedtemplates-com/lifecycle/testedtemplates-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/testedtemplates-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/testedtemplates-com/conformance/testedtemplates-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/testedtemplates-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/testedtemplates-com/llms/testedtemplates-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/testedtemplates-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/testedtemplates-com/mcp/testedtemplates-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/testedtemplates-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/testedtemplates-com/well-known/testedtemplates-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/testedtemplates-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/testedtemplates-com/hosts/testedtemplates-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/testedtemplates-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/testedtemplates-com/integrations/testedtemplates-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/testedtemplates-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/testedtemplates-com/packages/testedtemplates-com-packages.yml
  title: ''
  type: SDKs
  url: packages/testedtemplates-com-packages.yml
- group: build
  href: https://artifacts.apis.io/testedtemplates-com/packages/testedtemplates-com-packages.yml
  title: ''
  type: Packages
  url: packages/testedtemplates-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/testedtemplates-com/security/testedtemplates-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testedtemplates-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://testedtemplates.com/
- group: docs
  title: ''
  type: Documentation
  url: https://testedtemplates.com/notes/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://testedtemplates.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://testedtemplates.com/feed.xml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://testedtemplates.com/llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://testedtemplates.com/.well-known/agent-skills/index.json
created: '2026-11-25'
description: Tested Templates & Tools (testedtemplates.com) is run by Chris, an individual based in Illinois, and sells spreadsheet templates and kits for freelancers, Etsy sellers, landlords, households and self-hosters, each recalculated and tested before it ships. The site also publishes free personal-finance and tax calculators, server and Claude Code guides (systemd, sudoers, ufw), a local server-and-secret guardrails MCP server with a public directory endpoint, and builds websites for local businesses. It publishes no REST API.
image: https://testedtemplates.com/img/paycheck.png
layout: provider
mcp_servers:
- description: Remote MCP server at testedtemplates.com; 7 tools listed.
  name: Tested Templates Ops Guardrails MCP Server
  slug: testedtemplates-ops-guardrails-directory
modified: '2026-11-25'
name: Tested Templates & Tools
nav: Providers
network: true
overview: 'Tested Templates & Tools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spreadsheet Templates, Personal Finance, Calculators, and MCP.


  Tested Templates & Tools'' developer surface includes CLI, authentication, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Tested Templates & Tools Plans Pricing
  plan_count: 3
  slug: testedtemplates-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Tested Templates & Tools Rate Limits
  slug: testedtemplates-com-rate-limits
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 25.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.1
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tested Templates & Tools Authentication
  slug: testedtemplates-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tested Templates & Tools Domain Security
  slug: testedtemplates-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: server-lockout-check
  slug: testedtemplates-com-server-lockout-check
  url: https://artifacts.apis.io/testedtemplates-com/skills/testedtemplates-com-server-lockout-check.md
slug: testedtemplates-com
tags:
- Company
- Spreadsheet Templates
- Personal Finance
- Calculators
- MCP
- Self-Hosting
- Freelancers
website: https://testedtemplates.com/
---
