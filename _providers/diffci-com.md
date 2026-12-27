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
    agent_skills: partial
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: DiffCI provides AI‑agent enabled CI analysis APIs as described in their documentation.
  name: DiffCI API
  slug: diffci-api
- description: Remote streamable-HTTP MCP server (registry name io.github.DiffCI/diffci) giving AI coding agents affected-test validation plans, CI report interpretation and GitHub Actions workflow isolation checks;
  name: DiffCI MCP Server
  slug: diffci-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/diffci-com/plans/diffci-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/diffci-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/diffci-com/well-known/diffci-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/diffci-com-well-known.yml
- group: build
  href: https://artifacts.apis.io/diffci-com/integrations/diffci-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/diffci-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/diffci-com/packages/diffci-com-packages.yml
  title: ''
  type: SDKs
  url: packages/diffci-com-packages.yml
- group: build
  href: https://artifacts.apis.io/diffci-com/packages/diffci-com-packages.yml
  title: ''
  type: Packages
  url: packages/diffci-com-packages.yml
- group: build
  href: https://artifacts.apis.io/diffci-com/cli/diffci-com-cli.yml
  title: ''
  type: CLI
  url: cli/diffci-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/diffci-com/llms/diffci-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diffci-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/diffci-com/mcp/diffci-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/diffci-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/diffci-com/hosts/diffci-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diffci-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/diffci-com/vendors/diffci-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/diffci-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://diffci.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DiffCI
- group: docs
  title: ''
  type: Documentation
  url: https://diffci.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://diffci.com/mcp-server
- group: auth
  href: https://artifacts.apis.io/diffci-com/security/diffci-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diffci-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://diffci.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://diffci.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.diffci.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/DiffCI/core/releases
- group: commercial
  href: https://artifacts.apis.io/diffci-com/terms/diffci-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diffci-com-terms-of-service.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/diffci/core
coverage:
  checked: '2026-12-02'
  detail: Provider's documentation pages are HTML only and do not expose any OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://diffci.com/guides
  - status: 200
    url: https://diffci.com/mcp-server
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: DiffCI provides change‑aware continuous‑integration analysis and test selection tooling. It offers an open‑core CLI and hosted service that measures CI waste by identifying impacted tests and jobs after code changes, enabling developers to run only necessary tests while preserving full‑run safety. The project is open‑source, with a commercial SaaS offering for larger teams, and integrates with GitHub Actions, npm, and AI agents to optimize CI cost and reliability.
image: https://diffci.com/assets/diffci-social-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at diffci.com; 3 tools listed.
  name: DiffCI MCP Server
  slug: diffci-mcp-server
modified: '2026-12-02'
name: DiffCI
nav: Providers
network: true
overview: 'DiffCI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CI, Test Selection, Open Source, and Software-as-a-Service.


  DiffCI''s developer surface includes CLI, documentation, getting-started guide, pricing, changelog, and 16 more developer resources.'
plans:
- name: DiffCI Plans Pricing
  plan_count: 3
  slug: diffci-com-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 29.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.11
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diffci-com/diffci-com-2026-11-03T130646.png
security:
- kind: domain-security
  name: DiffCI Domain Security
  slug: diffci-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: diffci-com
tags:
- Company
- CI
- Test Selection
- Open Source
- Software-as-a-Service
website: https://diffci.com/
---
