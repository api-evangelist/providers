---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: na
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
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pyxmark provides AI‑agent‑ready vendor checks via an MCP endpoint for automated workflows.
  name: Pyxmark MCP
  slug: pyxmark-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/pyxmark-com/security/pyxmark-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pyxmark-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/pyxmark-com/llms/pyxmark-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pyxmark-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pyxmark-com/mcp/pyxmark-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pyxmark-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pyxmark-com/well-known/pyxmark-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pyxmark-com-security.txt
- group: auth
  href: https://artifacts.apis.io/pyxmark-com/well-known/pyxmark-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pyxmark-com-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/pyxmark-com/well-known/pyxmark-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pyxmark-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pyxmark-com/hosts/pyxmark-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pyxmark-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pyxmark-com/vendors/pyxmark-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pyxmark-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://mcp.pyxmark.com/status
- group: auth
  href: https://artifacts.apis.io/pyxmark-com/security/pyxmark-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pyxmark-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pyxmark-com/security/pyxmark-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyxmark-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pyxmark.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pyxmark.com/methodology
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.pyxmark.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://pyxmark.com/setup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pyxmark.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pyxmark.com/terms
created: '2026-11-22'
description: Pyxmark provides AI‑agent‑ready vendor checks, screening companies and individuals against US, UN, UK and EU sanctions lists, SEC filings and domain age before payment. The service offers a free daily quota, detailed dated reports, and integrates via an MCP endpoint for automated workflows, helping finance teams and AI agents avoid fraud and compliance risks.
image: https://pyxmark.com/logo-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pyxmark.com.
  name: Pyxmark MCP Server
  slug: pyxmark-com-mcp-yml
modified: '2026-11-22'
name: Pyxmark
nav: Providers
network: true
overview: 'Pyxmark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Compliance, Artificial Intelligence, Vendor Check, and Sanctions.


  Pyxmark''s developer surface includes documentation, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 20.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pyxmark Domain Security
  slug: pyxmark-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pyxmark Vulnerability Disclosure
  slug: pyxmark-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pyxmark-com
tags:
- Finance
- Compliance
- Artificial Intelligence
- Vendor Check
- Sanctions
website: https://pyxmark.com/
---
