---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: EAAPulse Agentic Access
  operation_count: 3
  slug: eaapulse-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://eaapulse.com
  baseurl_source: declared
  description: The Badge API from EAAPulse, for badge.
  name: EAAPulse Badge API
  slug: eaapulse-com-badge-api
- baseURL: https://eaapulse.com
  baseurl_source: declared
  description: The Check API from EAAPulse, for check.
  name: EAAPulse Check API
  slug: eaapulse-com-check-api
- baseURL: https://eaapulse.com
  baseurl_source: declared
  description: The Scan API from EAAPulse, for scan.
  name: EAAPulse Scan API
  slug: eaapulse-com-scan-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/eaapulse-com/agentic-access/eaapulse-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eaapulse-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/eaapulse-com/plans/eaapulse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eaapulse-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eaapulse-com/rules/eaapulse-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eaapulse-com-rules.yml
- group: build
  href: https://artifacts.apis.io/eaapulse-com/cli/eaapulse-com-cli.yml
  title: ''
  type: CLI
  url: cli/eaapulse-com-cli.yml
- group: design
  href: https://artifacts.apis.io/eaapulse-com/conventions/eaapulse-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eaapulse-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://eaapulse.com/privacy
- group: design
  href: https://artifacts.apis.io/eaapulse-com/errors/eaapulse-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eaapulse-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eaapulse-com/conformance/eaapulse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eaapulse-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/eaapulse-com/overlays/eaapulse-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eaapulse-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/eaapulse-com/llms/eaapulse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eaapulse-com-llms.txt
- group: build
  href: https://artifacts.apis.io/eaapulse-com/mcp/eaapulse-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/eaapulse-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eaapulse-com/mcp/eaapulse-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eaapulse-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eaapulse-com/well-known/eaapulse-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eaapulse-com-security.txt
- group: agent
  href: https://artifacts.apis.io/eaapulse-com/well-known/eaapulse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eaapulse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/eaapulse-com/hosts/eaapulse-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eaapulse-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/eaapulse-com/integrations/eaapulse-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eaapulse-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eaapulse-com/vendors/eaapulse-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eaapulse-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/eaapulse-com/packages/eaapulse-com-packages.yml
  title: ''
  type: SDKs
  url: packages/eaapulse-com-packages.yml
- group: build
  href: https://artifacts.apis.io/eaapulse-com/packages/eaapulse-com-packages.yml
  title: ''
  type: Packages
  url: packages/eaapulse-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/eaapulse-com/security/eaapulse-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eaapulse-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eaapulse-com/security/eaapulse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eaapulse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eaapulse.com/
- group: other
  title: ''
  type: APIsJSON
  url: https://eaapulse.com/.well-known/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://eaapulse.com/guides
- group: agent
  title: ''
  type: LLMsTxt
  url: https://eaapulse.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://eaapulse.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eaapulse.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eaapulse.com/privacy
created: '2026-12-24'
description: EAAPulse is an automated web accessibility pre-audit service for the European Accessibility Act (Directive (EU) 2019/882), WCAG 2.2 AA and EN 301 549. It scans public web pages against deterministic accessibility criteria, reports contrast and ARIA landmark issues with suggested HTML/CSS fixes, drafts EU accessibility statements, and runs weekly regression (drift) monitoring. It exposes a keyless read-only check API, a JSON scan/report API and an MCP endpoint. The site describes itself as a technical diagnostic tool, not legal certification; support is handled via SlateRule (support@slaterule.com) and billing through Polar.sh as merchant of record.
image: https://eaapulse.com/og-image.png
layout: provider
mcp_servers:
- description: 'A local stdio MCP server published on npm as eaapulse-mcp (MIT). It runs automated WCAG 2.2 AA and EU EAA pre-audit checks against public URLs by calling the keyless EAAPulse GET /api/check endpoint, '
  name: EAAPulse MCP Server
  slug: eaapulse-mcp-server
modified: '2026-12-24'
name: EAAPulse
nav: Providers
network: true
overview: 'EAAPulse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Badge API, Check API, and Scan API. Tagged areas include Company, Accessibility, WCAG, European Accessibility Act, and Compliance.


  The EAAPulse catalog on APIs.io includes 1 Spectral governance ruleset.


  EAAPulse''s developer surface includes CLI, documentation, pricing, and 25 more developer resources.'
plans:
- name: EAAPulse Plans Pricing
  plan_count: 3
  slug: eaapulse-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: EAAPulse Rate Limits
  slug: eaapulse-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: EAAPulse API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: eaapulse-com-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 55.8
    developer_ergonomics: 25.6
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
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EAAPulse Authentication
  slug: eaapulse-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EAAPulse Domain Security
  slug: eaapulse-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EAAPulse Vulnerability Disclosure
  slug: eaapulse-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eaapulse-com
tags:
- Company
- Accessibility
- WCAG
- European Accessibility Act
- Compliance
- Web Scanning
- Monitoring
website: https://eaapulse.com/
---
