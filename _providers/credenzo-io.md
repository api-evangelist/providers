---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 32.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://credenzo.io/v1
  baseurl_source: declared
  description: 'Static, read-only JSON API at mcp-audit.dev that publishes facts about public MCP server packages (npm and PyPI): registry listing and verification, maintainer, known vulnerabilities with fixed versio'
  name: Credenzo Verdict API
  slug: verdict-api
- description: credenzo mcp runs Credenzo as a local stdio MCP server (registry name io.github.adudley78/credenzo, installed with uvx credenzo mcp) so an agent can vet an MCP server package before installing it, gra
  name: Credenzo MCP Server
  slug: mcp-server
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/credenzo-io/plans/credenzo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/credenzo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/credenzo-io/rules/credenzo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/credenzo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/credenzo-io/json-ld/credenzo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/credenzo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/credenzo-io/vocabulary/credenzo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/credenzo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/credenzo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/credenzo-io/data-model/credenzo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/credenzo-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/credenzo-io/cli/credenzo-io-cli.yml
  title: ''
  type: CLI
  url: cli/credenzo-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/credenzo-io/changelog/credenzo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/credenzo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/credenzo-io/conventions/credenzo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/credenzo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/credenzo-io/authentication/credenzo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/credenzo-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/credenzo-io/lifecycle/credenzo-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/credenzo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/credenzo-io/lifecycle/credenzo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/credenzo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/credenzo-io/errors/credenzo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/credenzo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/credenzo-io/conformance/credenzo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credenzo-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/credenzo-io/mcp/credenzo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/credenzo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/credenzo-io/mcp/credenzo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/credenzo-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/credenzo-io/well-known/credenzo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/credenzo-io-security.txt
- group: agent
  href: https://artifacts.apis.io/credenzo-io/well-known/credenzo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/credenzo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/credenzo-io/hosts/credenzo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/credenzo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/credenzo-io/integrations/credenzo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/credenzo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/credenzo-io/vendors/credenzo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/credenzo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/credenzo-io/packages/credenzo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/credenzo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/credenzo-io/packages/credenzo-io-packages.yml
  title: ''
  type: Packages
  url: packages/credenzo-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/credenzo-io/security/credenzo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/credenzo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/credenzo-io/security/credenzo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credenzo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://credenzo.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://credenzo.io/start/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/adudley78/credenzo/blob/main/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://credenzo.io/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adudley78
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/adudley78/credenzo
- group: operate
  title: ''
  type: ChangeLog
  url: https://credenzo.io/learn/whats-new/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/adudley78/credenzo/blob/main/docs/privacy.md
- group: auth
  title: ''
  type: Security
  url: https://credenzo.io/security/
- group: operate
  title: ''
  type: Support
  url: https://github.com/adudley78/credenzo/issues
- group: other
  title: ''
  type: Leadership
  url: https://credenzo.io/learn/team/
- group: commercial
  title: ''
  type: License
  url: https://github.com/adudley78/credenzo/blob/main/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://credenzo.io/research/
- group: company
  title: ''
  type: Newsletter
  url: https://credenzo.io/subscribe/
- group: other
  title: ''
  type: SBOM
  url: https://credenzo.io/security/
created: '2026-12-24'
description: Credenzo (formerly mcp-audit) is an open-source, Apache 2.0 supply-chain security scanner for MCP servers and AI agent files. Its offline CLI finds MCP configs, skills, plugins and agent instruction files across AI clients and checks them for known malicious packages, published advisories, hidden instructions and unsafe settings, with a lockfile for drift, a GitHub Action, SARIF/CycloneDX/OpenVEX output and a stdio MCP server. It also publishes a free, unauthenticated static Verdict API at mcp-audit.dev with per-package facts about public MCP server packages, and a signed weekly OSV advisory feed.
image: https://credenzo.io/assets/og-image.png
json_schemas:
- name: mcp-audit verdict
  property_count: 10
  slug: credenzo-io-verdict
jsonld:
- class_count: 2
  name: Credenzo Io Context
  property_count: 28
  slug: credenzo-io-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 4 tools listed.
  name: Credenzo MCP Server
  slug: io-github-adudley78-credenzo
modified: '2026-12-24'
name: Credenzo
nav: Providers
network: true
overview: 'Credenzo is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Verdict API, and 1 more. Tagged areas include Company, MCP, Security, Supply Chain Security, and AI Agents.


  The Credenzo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Credenzo''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, support, and 33 more developer resources.'
plans:
- name: Credenzo Plans Pricing
  plan_count: 1
  slug: credenzo-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Credenzo Rate Limits
  slug: credenzo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Credenzo API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: credenzo-io-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 39.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.72
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 25.6
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 35.7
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Credenzo Authentication
  slug: credenzo-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Credenzo Domain Security
  slug: credenzo-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Credenzo Vulnerability Disclosure
  slug: credenzo-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: vet-mcp-package
  slug: credenzo-io-vet-mcp-package
  url: https://artifacts.apis.io/credenzo-io/skills/credenzo-io-vet-mcp-package.md
slug: credenzo-io
tags:
- Company
- MCP
- Security
- Supply Chain Security
- AI Agents
- Open Source
- Vulnerability Management
- Developer Tools
website: https://credenzo.io/
---
