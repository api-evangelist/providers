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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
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
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ScriptVouch Agentic Access
  operation_count: 4
  slug: scriptvouch-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://scriptvouch.com
  baseurl_source: declared
  description: The Badge API from ScriptVouch, for badge.
  name: ScriptVouch Badge API
  slug: scriptvouch-com-badge-api
- baseURL: https://scriptvouch.com
  baseurl_source: declared
  description: The Check API from ScriptVouch, for check.
  name: ScriptVouch Check API
  slug: scriptvouch-com-check-api
- baseURL: https://scriptvouch.com
  baseurl_source: declared
  description: The Diff API from ScriptVouch, for diff.
  name: ScriptVouch Diff API
  slug: scriptvouch-com-diff-api
- baseURL: https://scriptvouch.com
  baseurl_source: declared
  description: The Scan API from ScriptVouch, for scan.
  name: ScriptVouch Scan API
  slug: scriptvouch-com-scan-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/scriptvouch-com/agentic-access/scriptvouch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scriptvouch-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scriptvouch-com/plans/scriptvouch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scriptvouch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scriptvouch-com/rules/scriptvouch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scriptvouch-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/scriptvouch-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/scriptvouch-com/cli/scriptvouch-com-cli.yml
  title: ''
  type: CLI
  url: cli/scriptvouch-com-cli.yml
- group: design
  href: https://artifacts.apis.io/scriptvouch-com/conventions/scriptvouch-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scriptvouch-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://scriptvouch.com/privacy
- group: auth
  href: https://artifacts.apis.io/scriptvouch-com/authentication/scriptvouch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scriptvouch-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/scriptvouch-com/errors/scriptvouch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scriptvouch-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scriptvouch-com/conformance/scriptvouch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scriptvouch-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/scriptvouch-com/overlays/scriptvouch-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scriptvouch-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/scriptvouch-com/llms/scriptvouch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scriptvouch-com-llms.txt
- group: build
  href: https://artifacts.apis.io/scriptvouch-com/mcp/scriptvouch-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/scriptvouch-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scriptvouch-com/mcp/scriptvouch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scriptvouch-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/scriptvouch-com/well-known/scriptvouch-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scriptvouch-com-security.txt
- group: agent
  href: https://artifacts.apis.io/scriptvouch-com/well-known/scriptvouch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scriptvouch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scriptvouch-com/hosts/scriptvouch-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scriptvouch-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/scriptvouch-com/integrations/scriptvouch-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/scriptvouch-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scriptvouch-com/vendors/scriptvouch-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scriptvouch-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/scriptvouch-com/packages/scriptvouch-com-packages.yml
  title: ''
  type: SDKs
  url: packages/scriptvouch-com-packages.yml
- group: build
  href: https://artifacts.apis.io/scriptvouch-com/packages/scriptvouch-com-packages.yml
  title: ''
  type: Packages
  url: packages/scriptvouch-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://scriptvouch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scriptvouch.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://scriptvouch.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scriptvouch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scriptvouch.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@slaterule.com
- group: auth
  href: https://artifacts.apis.io/scriptvouch-com/security/scriptvouch-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scriptvouch-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scriptvouch-com/security/scriptvouch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scriptvouch-com-domain-security.yml
created: '2026-12-24'
description: ScriptVouch is a hosted PCI DSS 4.0.1 client-side script integrity service, run by SlateRule, for payment pages. It inventories checkout scripts, computes SHA-256/SHA-384 hashes, separates first-party payment hosts from third-party tag origins, audits HTTP security headers, generates Content-Security-Policy-Report-Only headers and ingests CSP reports, and exports evidence packs supporting Requirements 6.4.3 and 11.6.1 without injecting JavaScript into the checkout. It exposes a small public HTTP API and an MCP server.
image: https://scriptvouch.com/og-image.png
layout: provider
mcp_servers:
- description: 'Local stdio MCP server published by ScriptVouch on npm. It wraps the keyless ScriptVouch public API (GET /api/check) to inventory payment-page scripts for PCI DSS 4.0.1 Requirements 6.4.3 and 11.6.1, '
  name: ScriptVouch MCP Server
  slug: scriptvouch-mcp
modified: '2026-12-24'
name: ScriptVouch
nav: Providers
network: true
overview: 'ScriptVouch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Badge API, Check API, Diff API, and 1 more. Tagged areas include Company, PCI DSS, Script Integrity, Subresource Integrity, and Content Security Policy.


  The ScriptVouch catalog on APIs.io includes 1 Spectral governance ruleset.


  ScriptVouch''s developer surface includes CLI, authentication, documentation, pricing, support, and 24 more developer resources.'
plans:
- name: ScriptVouch Plans Pricing
  plan_count: 3
  slug: scriptvouch-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: ScriptVouch Rate Limits
  slug: scriptvouch-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ScriptVouch API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: scriptvouch-com-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 19.5
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.68
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 56.3
    developer_ergonomics: 43.6
    discoverability: 88.3
    operational_transparency: 9.5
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
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ScriptVouch Authentication
  slug: scriptvouch-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ScriptVouch Domain Security
  slug: scriptvouch-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ScriptVouch Vulnerability Disclosure
  slug: scriptvouch-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: audit-payment-page
  slug: scriptvouch-com-audit-payment-page
  url: https://artifacts.apis.io/scriptvouch-com/skills/scriptvouch-com-audit-payment-page.md
- name: diff-script-inventory
  slug: scriptvouch-com-diff-script-inventory
  url: https://artifacts.apis.io/scriptvouch-com/skills/scriptvouch-com-diff-script-inventory.md
- name: embed-compliance-badge
  slug: scriptvouch-com-embed-compliance-badge
  url: https://artifacts.apis.io/scriptvouch-com/skills/scriptvouch-com-embed-compliance-badge.md
slug: scriptvouch-com
tags:
- Company
- PCI DSS
- Script Integrity
- Subresource Integrity
- Content Security Policy
- Security
- Compliance
- Payments
website: https://scriptvouch.com/
---
