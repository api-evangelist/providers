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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 31.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Model Context Protocol server exposing Brazilian tax tools (CNPJ, NF-e, SPED, eSocial, Simples Nacional, NCM/CFOP tables, Banco Central indexes and tax reform simulation) to Claude, Cursor and other M
  name: MCP Fiscal Brasil MCP Server
  slug: mcp-fiscal-brasil-mcp-server
- baseURL: http://{host}:8000
  baseurl_source: declared
  description: Self-hosted FastAPI HTTP API (mcp-fiscal-api) over the same core, for integrations that do not speak MCP. Read endpoints for CNPJ, CPF, CEP, Simples Nacional, IBGE municipalities and NF-e access keys,
  name: MCP Fiscal Brasil REST API
  slug: mcp-fiscal-brasil-rest-api
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/dehor-dev/rate-limits/dehor-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dehor-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dehor-dev/plans/dehor-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dehor-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dehor-dev/rules/dehor-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/dehor-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/dehor-dev/vocabulary/dehor-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dehor-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dehor-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/dehor-dev/cli/dehor-dev-cli.yml
  title: ''
  type: CLI
  url: cli/dehor-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/dehor-dev/changelog/dehor-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dehor-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/dehor-dev/conventions/dehor-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dehor-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dehor-dev/security/dehor-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dehor-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dehor-dev/security/dehor-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dehor-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dehor-dev/authentication/dehor-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dehor-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/dehor-dev/lifecycle/dehor-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dehor-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dehor-dev/lifecycle/dehor-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dehor-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dehor-dev/conformance/dehor-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dehor-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dehor-dev/llms/dehor-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dehor-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/dehor-dev/mcp/dehor-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dehor-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dehor-dev/mcp/dehor-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dehor-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/dehor-dev/hosts/dehor-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dehor-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/dehor-dev/integrations/dehor-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dehor-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dehor-dev/vendors/dehor-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dehor-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/dehor-dev/packages/dehor-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/dehor-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/dehor-dev/packages/dehor-dev-packages.yml
  title: ''
  type: Packages
  url: packages/dehor-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/dehor-dev/security/dehor-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dehor-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fiscal.dehor.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://dehor-labs.github.io/mcp-fiscal-brasil/
- group: docs
  title: ''
  type: APIReference
  url: https://dehor-labs.github.io/mcp-fiscal-brasil/interfaces/rest-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://dehor-labs.github.io/mcp-fiscal-brasil/getting-started/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DeHor-Labs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/DeHor-Labs/mcp-fiscal-brasil
- group: operate
  title: ''
  type: Support
  url: https://github.com/DeHor-Labs/mcp-fiscal-brasil/issues
- group: operate
  title: ''
  type: Forum
  url: https://github.com/DeHor-Labs/mcp-fiscal-brasil/discussions
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/DeHor-Labs/mcp-fiscal-brasil/blob/main/CHANGELOG.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dehor.dev/privacy
- group: operate
  title: ''
  type: Contact
  url: https://dehor.dev/contact
- group: commercial
  title: ''
  type: License
  url: https://github.com/DeHor-Labs/mcp-fiscal-brasil/blob/main/LICENSE
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dehor.dev/privacy
created: '2026-12-24'
description: MCP Fiscal Brasil is an open-source (MIT) Brazilian tax toolkit by Nikolas de Hor and DeHor Labs (Sao Paulo, Brazil), published from dehor.dev. One Python core ships as a Model Context Protocol server, a Python SDK, a CLI (mcp-fiscal) and a self-hosted FastAPI REST API (mcp-fiscal-api), covering CNPJ and CPF lookups, NF-e/NFC-e/CT-e validation and DANFE generation, SPED and eSocial parsing, Simples Nacional and MEI status, offline NCM/CFOP/CST/CEST/ICMS tables, Banco Central indexes (Selic, IPCA, PTAX) and simulation of the 2026 tax reform (IBS/CBS). It runs on the user's own machine via uvx or pip, draws on public sources such as BrasilAPI, and needs no sign-up or API key.
image: https://dehor.dev/img/dehor-pt.jpg
layout: provider
mcp_servers:
- description: MCP server; 47 tools listed.
  name: MCP Fiscal Brasil MCP server
  slug: mcp-fiscal-brasil-mcp-server
modified: '2026-12-24'
name: MCP Fiscal Brasil
nav: Providers
network: true
overview: 'MCP Fiscal Brasil is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, MCP, Brazil, Tax, and Accounting.


  The MCP Fiscal Brasil catalog on APIs.io includes 1 Spectral governance ruleset.


  MCP Fiscal Brasil''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 29 more developer resources.'
plans:
- name: MCP Fiscal Brasil Plans Pricing
  plan_count: 1
  slug: dehor-dev-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: MCP Fiscal Brasil Rate Limits
  slug: dehor-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: MCP Fiscal Brasil API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: dehor-dev-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.3
      score: 30.9
      weight: 0.15
    base: 36.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.1
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.8
    catalog_earned_first_party: 16.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 11.3
    developer_ergonomics: 62.2
    discoverability: 63.3
    operational_transparency: 54.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MCP Fiscal Brasil Authentication
  slug: dehor-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MCP Fiscal Brasil Domain Security
  slug: dehor-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: MCP Fiscal Brasil Vulnerability Disclosure
  slug: dehor-dev-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: nfe-validation
  slug: dehor-dev-nfe-validation
  url: https://artifacts.apis.io/dehor-dev/skills/dehor-dev-nfe-validation.md
- name: sped-summary
  slug: dehor-dev-sped-summary
  url: https://artifacts.apis.io/dehor-dev/skills/dehor-dev-sped-summary.md
- name: supplier-due-diligence
  slug: dehor-dev-supplier-due-diligence
  url: https://artifacts.apis.io/dehor-dev/skills/dehor-dev-supplier-due-diligence.md
slug: dehor-dev
tags:
- Company
- MCP
- Brazil
- Tax
- Accounting
- Invoicing
- Open Source
- Government Data
website: https://fiscal.dehor.dev/
---
