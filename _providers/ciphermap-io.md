---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 29.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A local stdio JSON-RPC 2.0 Model Context Protocol server started with 'ciphermap mcp --workspace .' from the CipherMap native CLI. It gives coding agents tools to scan a workspace for quantum-vulnerab
  name: CipherMap MCP Referee
  slug: ciphermap-mcp-referee
- baseURL: https://www.ciphermap.io
  baseurl_source: declared
  description: 'HTTP endpoints on www.ciphermap.io that distribute the CipherMap native CLI: a pinned-digest install script, a Linux x86_64 CI runner binary fetched with a Bearer license key and verified against the '
  name: CipherMap Distribution API
  slug: ciphermap-io-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/ciphermap-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ciphermap-io/integrations/ciphermap-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ciphermap-io-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ciphermap-io/plans/ciphermap-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ciphermap-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ciphermap-io/rules/ciphermap-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ciphermap-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ciphermap-io/json-ld/ciphermap-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ciphermap-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ciphermap-io/vocabulary/ciphermap-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ciphermap-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ciphermap-io/data-model/ciphermap-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ciphermap-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/ciphermap-io/cli/ciphermap-io-cli.yml
  title: ''
  type: CLI
  url: cli/ciphermap-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/ciphermap-io/changelog/ciphermap-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ciphermap-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ciphermap-io/conventions/ciphermap-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ciphermap-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/ciphermap-io/sandbox/ciphermap-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ciphermap-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ciphermap-io/authentication/ciphermap-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ciphermap-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ciphermap-io/lifecycle/ciphermap-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ciphermap-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ciphermap-io/errors/ciphermap-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ciphermap-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ciphermap-io/conformance/ciphermap-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ciphermap-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ciphermap-io/llms/ciphermap-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ciphermap-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ciphermap-io/mcp/ciphermap-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ciphermap-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ciphermap-io/mcp/ciphermap-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ciphermap-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ciphermap-io/well-known/ciphermap-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ciphermap-io-security.txt
- group: auth
  href: https://artifacts.apis.io/ciphermap-io/well-known/ciphermap-io-ciphermap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ciphermap-io-ciphermap-security.txt
- group: agent
  href: https://artifacts.apis.io/ciphermap-io/well-known/ciphermap-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ciphermap-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ciphermap-io/hosts/ciphermap-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ciphermap-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ciphermap-io/vendors/ciphermap-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ciphermap-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ciphermap-io/packages/ciphermap-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ciphermap-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ciphermap-io/packages/ciphermap-io-packages.yml
  title: ''
  type: Packages
  url: packages/ciphermap-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.ciphermap.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ciphermap.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.ciphermap.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ciphermap.io/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ciphermap-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ciphermap.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ciphermap.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ciphermap.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.ciphermap.io/support
- group: auth
  title: ''
  type: Security
  url: https://www.ciphermap.io/security
- group: build
  title: ''
  type: Integrations
  url: https://www.ciphermap.io/integrations
- group: company
  title: ''
  type: About
  url: https://www.ciphermap.io/about
- group: start
  title: ''
  type: Sandbox
  url: https://www.ciphermap.io/playground
- group: auth
  href: https://artifacts.apis.io/ciphermap-io/security/ciphermap-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ciphermap-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ciphermap-io/security/ciphermap-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciphermap-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ciphermap.io/privacy
created: '2026-12-24'
description: CipherMap is the post-quantum cryptography (PQC) product of Ciphermap Technologies LLC, a Colorado, United States company. It ships a local, offline-first native CLI that scans source code in twelve languages, archives, keystores and binaries for quantum-vulnerable cryptography, emits signed CycloneDX 1.7 (ECMA-424) Cryptographic Bills of Materials, SARIF, OpenVEX and NIST OSCAL exports, maps findings to regulatory mandates such as NSA CNSA 2.0, NIST FIPS 203/204/205 and PCI DSS v4.0.1, and exposes a local stdio Model Context Protocol (MCP) server ('ciphermap mcp') that coding agents in Claude Code, Cursor, VS Code and Windsurf use as a zero-egress verification referee. It also publishes a GitHub Action, Bitbucket Pipelines integration and a self-hosted fleet console (ciphermap server). The MCP registry lists it as 'CipherMap PQC, CycloneDX 1.7 CBOM & Compliance Referee'.
image: https://www.ciphermap.io/icon.svg
json_schemas:
- name: GetInstallShResponse
  property_count: 1
  slug: ciphermap-io-get-install-sh-response
jsonld:
- class_count: 1
  name: Ciphermap Io Context
  property_count: 1
  slug: ciphermap-io-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 11 tools listed.
  name: CipherMap MCP Referee
  slug: ciphermap-mcp-referee
modified: '2026-12-24'
name: CipherMap
nav: Providers
network: true
overview: 'CipherMap is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Distribution API, and 1 more. Tagged areas include Company, Post-Quantum Cryptography, Security, CBOM, and CycloneDX.


  The CipherMap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CipherMap''s developer surface includes CLI, changelog, sandbox, authentication, documentation, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: CipherMap Plans Pricing
  plan_count: 5
  slug: ciphermap-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: CipherMap Rate Limits
  slug: ciphermap-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: CipherMap API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: ciphermap-io-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 15.1
      score: 36.9
      weight: 0.15
    base: 42.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 52.9
    discoverability: 81.7
    operational_transparency: 28.6
  provenance:
    conformance: first-party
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
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CipherMap Authentication
  slug: ciphermap-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CipherMap Domain Security
  slug: ciphermap-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CipherMap Vulnerability Disclosure
  slug: ciphermap-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: install-ciphermap-ci-runner
  slug: ciphermap-io-install-ci-runner
  url: https://artifacts.apis.io/ciphermap-io/skills/ciphermap-io-install-ci-runner.md
slug: ciphermap-io
tags:
- Company
- Post-Quantum Cryptography
- Security
- CBOM
- CycloneDX
- Compliance
- MCP
- CLI
- Static Analysis
- DevSecOps
website: https://www.ciphermap.io/
---
