---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 15.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Eight read-only Model Context Protocol tools (kg_search, kg_entity, kg_related, kg_resolve, kg_audit_identity, kg_discover_identity, kg_lookup_entities, kg_status) for Wikidata entity search, selected
  name: Wikidata + Google Knowledge Graph MCP API
  slug: wikidata-google-knowledge-mcp-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/gitlab-io/rate-limits/gitlab-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitlab-io-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/gitlab-io/cli/gitlab-io-cli.yml
  title: ''
  type: CLI
  url: cli/gitlab-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/gitlab-io/changelog/gitlab-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gitlab-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/gitlab-io/conventions/gitlab-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gitlab-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-io/authentication/gitlab-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitlab-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/gitlab-io/lifecycle/gitlab-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gitlab-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gitlab-io/errors/gitlab-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gitlab-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gitlab-io/conformance/gitlab-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitlab-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gitlab-io/mcp/gitlab-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gitlab-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/gitlab-io/hosts/gitlab-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gitlab-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gitlab-io/integrations/gitlab-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gitlab-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gitlab-io/vendors/gitlab-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gitlab-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gitlab-io/packages/gitlab-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gitlab-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gitlab-io/packages/gitlab-io-packages.yml
  title: ''
  type: Packages
  url: packages/gitlab-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-io/security/gitlab-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitlab-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wikidata-google-knowledge-mcp-1be269.gitlab.io/
- group: docs
  title: ''
  type: APIReference
  url: https://wikidata-google-knowledge-mcp-1be269.gitlab.io/tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://wikidata-google-knowledge-mcp-1be269.gitlab.io/install/
- group: operate
  title: ''
  type: Support
  url: https://wikidata-google-knowledge-mcp-1be269.gitlab.io/troubleshooting/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wikidata-google-knowledge-mcp-1be269.gitlab.io/remote-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wikidata-google-knowledge-mcp-1be269.gitlab.io/remote-privacy/
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.com/revanalex/wikidata-google-knowledge-mcp
- group: operate
  title: ''
  type: Changelog
  url: https://gitlab.com/revanalex/wikidata-google-knowledge-mcp/-/blob/main/CHANGELOG.md
created: '2026-12-24'
description: Wikidata + Google Knowledge Graph MCP is an open-source Model Context Protocol server and CLI (wdkg) by Aleksandr Prokofyev (DondeGo, GitLab user revanalex) that lets AI agents search Wikidata, read selected facts and link their own records to Wikidata QIDs with deterministic, auditable evidence. It ships bounded candidate search, kind-specific entity resolution with explicit HOLD, AMBIGUOUS and NO_CANDIDATE answers, and an optional Google Knowledge Graph Search cross-check reported as provider concordance. Wikidata tools require no account; a public bounded remote MCP endpoint is also offered.
image: https://wikidata-google-knowledge-mcp-1be269.gitlab.io/assets/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at wikidata-knowledge-mcp.revanalex.workers.dev; 8 tools listed.
  name: Wikidata + Google Knowledge Graph MCP MCP Server
  slug: wikidata-google-knowledge
modified: '2026-12-24'
name: Wikidata + Google Knowledge Graph MCP
nav: Providers
network: true
overview: 'Wikidata + Google Knowledge Graph MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, wikidata, Google Knowledge Graph, Entity Resolution, and Entity Linking.


  Wikidata + Google Knowledge Graph MCP''s developer surface includes CLI, changelog, authentication, API reference, getting-started guide, support, and 17 more developer resources.'
plans:
- name: Wikidata + Google Knowledge Graph MCP Plans Pricing
  plan_count: 0
  slug: gitlab-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 12
  name: Wikidata + Google Knowledge Graph MCP Rate Limits
  slug: gitlab-io-rate-limits
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 28.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 68.3
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wikidata + Google Knowledge Graph MCP Authentication
  slug: gitlab-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wikidata + Google Knowledge Graph MCP Domain Security
  slug: gitlab-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gitlab-io
tags:
- MCP
- wikidata
- Google Knowledge Graph
- Entity Resolution
- Entity Linking
- Knowledge Graph
- Identity
- CLI
- Open Source
- AI Agents
website: https://wikidata-google-knowledge-mcp-1be269.gitlab.io/
---
