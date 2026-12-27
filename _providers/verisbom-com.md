---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: VeriSBOM Agentic Access
  operation_count: 4
  slug: verisbom-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://verisbom.com
  baseurl_source: declared
  description: The Analyze API from VeriSBOM, for analyze.
  name: VeriSBOM Analyze API
  slug: verisbom-com-analyze-api
- baseURL: https://verisbom.com
  baseurl_source: declared
  description: The Badge API from VeriSBOM, for badge.
  name: VeriSBOM Badge API
  slug: verisbom-com-badge-api
- baseURL: https://verisbom.com
  baseurl_source: declared
  description: The Check API from VeriSBOM, for check.
  name: VeriSBOM Check API
  slug: verisbom-com-check-api
- baseURL: https://verisbom.com
  baseurl_source: declared
  description: The Passes API from VeriSBOM, for passes.
  name: VeriSBOM Passes API
  slug: verisbom-com-passes-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/verisbom-com/agentic-access/verisbom-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verisbom-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/verisbom-com/plans/verisbom-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verisbom-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/verisbom-com/rules/verisbom-com-rules.yml
  title: ''
  type: Spectral
  url: rules/verisbom-com-rules.yml
- group: build
  href: https://artifacts.apis.io/verisbom-com/cli/verisbom-com-cli.yml
  title: ''
  type: CLI
  url: cli/verisbom-com-cli.yml
- group: design
  href: https://artifacts.apis.io/verisbom-com/conventions/verisbom-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verisbom-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/verisbom-com/sandbox/verisbom-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/verisbom-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://verisbom.com/privacy
- group: auth
  href: https://artifacts.apis.io/verisbom-com/authentication/verisbom-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verisbom-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/verisbom-com/lifecycle/verisbom-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/verisbom-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/verisbom-com/lifecycle/verisbom-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/verisbom-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/verisbom-com/errors/verisbom-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verisbom-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verisbom-com/conformance/verisbom-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verisbom-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/verisbom-com/overlays/verisbom-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/verisbom-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/verisbom-com/llms/verisbom-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verisbom-com-llms.txt
- group: build
  href: https://artifacts.apis.io/verisbom-com/mcp/verisbom-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/verisbom-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/verisbom-com/mcp/verisbom-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/verisbom-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/verisbom-com/well-known/verisbom-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verisbom-com-security.txt
- group: agent
  href: https://artifacts.apis.io/verisbom-com/well-known/verisbom-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verisbom-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/verisbom-com/hosts/verisbom-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/verisbom-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/verisbom-com/integrations/verisbom-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/verisbom-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/verisbom-com/vendors/verisbom-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/verisbom-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/verisbom-com/packages/verisbom-com-packages.yml
  title: ''
  type: SDKs
  url: packages/verisbom-com-packages.yml
- group: build
  href: https://artifacts.apis.io/verisbom-com/packages/verisbom-com-packages.yml
  title: ''
  type: Packages
  url: packages/verisbom-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://verisbom.com/guides/github-actions-eu-cra-sbom
- group: auth
  href: https://artifacts.apis.io/verisbom-com/security/verisbom-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verisbom-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verisbom-com/security/verisbom-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verisbom-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verisbom.com/
- group: other
  title: ''
  type: APIsJSON
  url: https://verisbom.com/.well-known/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://verisbom.com/guides
- group: agent
  title: ''
  type: LLMsTxt
  url: https://verisbom.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://verisbom.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verisbom.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verisbom.com/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://verisbom.com/refund
- group: other
  title: ''
  type: Disclaimer
  url: https://verisbom.com/disclaimer
created: '2026-12-24'
description: VeriSBOM is a software supply-chain inspection service operated by SlateRule (SlateRule Instruments) that analyzes public GitHub repositories, lockfiles and CycloneDX 1.5 / SPDX 2.3 SBOMs for OSV.dev and CISA KEV vulnerabilities, SPDX license clearance and EU Cyber Resilience Act technical readiness. It offers a keyless public HTTP API, hosted verification passes and badges, Annex VII dossier exports and an MCP server. It states it is not an EU Notified Body or legal counsel.
image: https://verisbom.com/og-image.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 3 tools listed.
  name: VeriSBOM MCP Server
  slug: verisbom-mcp-server
modified: '2026-12-24'
name: VeriSBOM
nav: Providers
network: true
overview: 'VeriSBOM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analyze API, Badge API, Check API, and 1 more. Tagged areas include Company, SBOM, Software Supply Chain Security, EU Cyber Resilience Act, and Vulnerability Management.


  The VeriSBOM catalog on APIs.io includes 1 Spectral governance ruleset.


  VeriSBOM''s developer surface includes CLI, sandbox, authentication, getting-started guide, documentation, pricing, and 29 more developer resources.'
plans:
- name: VeriSBOM Plans Pricing
  plan_count: 3
  slug: verisbom-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: VeriSBOM Rate Limits
  slug: verisbom-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: VeriSBOM API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: verisbom-com-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.89
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 54.8
    developer_ergonomics: 55.8
    discoverability: 88.3
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VeriSBOM Authentication
  slug: verisbom-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VeriSBOM Domain Security
  slug: verisbom-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: VeriSBOM Vulnerability Disclosure
  slug: verisbom-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: verisbom-com
tags:
- Company
- SBOM
- Software Supply Chain Security
- EU Cyber Resilience Act
- Vulnerability Management
- License Compliance
- CycloneDX
- SPDX
- Compliance
website: https://verisbom.com/
---
