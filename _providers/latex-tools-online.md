---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The LaTeX Tools platform offers free online OCR and conversion tools accessible via a web interface. Documentation is available at the provider's docs site, but no machine‑readable API contract was fo
  name: LaTeX Tools API
  slug: latex-tools-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/latex-tools-online/security/latex-tools-online-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/latex-tools-online-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/latex-tools-online/llms/latex-tools-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latex-tools-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/latex-tools-online/mcp/latex-tools-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/latex-tools-online-mcp.yml
- group: auth
  href: https://artifacts.apis.io/latex-tools-online/well-known/latex-tools-online-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/latex-tools-online-security.txt
- group: agent
  href: https://artifacts.apis.io/latex-tools-online/well-known/latex-tools-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latex-tools-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/latex-tools-online/hosts/latex-tools-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latex-tools-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/latex-tools-online/vendors/latex-tools-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latex-tools-online-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://latex-tools.online/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://latex-tools.online/docs/#mcp
- group: auth
  href: https://artifacts.apis.io/latex-tools-online/security/latex-tools-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/latex-tools-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/latex-tools-online/security/latex-tools-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latex-tools-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latex-tools.online/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latex-tools.online/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latex-tools.online/terms/
created: '2026-11-14'
description: LaTeX Tools provides free, privacy‑friendly online OCR services that convert images of mathematical formulas, tables, and PDFs into LaTeX code. Users can upload screenshots or handwritten input via web or AI assistants, receiving clean LaTeX, PNG, SVG, or PDF outputs instantly. The platform emphasizes no sign‑up, no API key, and minimal anonymous data collection, making it accessible for students, researchers, and developers needing quick LaTeX generation without registration.
layout: provider
mcp_servers:
- description: Remote MCP server at latex-tools.online.
  name: LaTeX Tools MCP Server
  slug: latex-tools-online-mcp-yml
modified: '2026-11-14'
name: LaTeX Tools
nav: Providers
network: true
overview: 'LaTeX Tools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include OCR, LaTeX, PDF Extraction, and Math Tools.


  LaTeX Tools'' developer surface includes documentation, getting-started guide, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 15.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 65.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latex-tools-online/latex-tools-online-2026-12-08T224000.png
security:
- kind: domain-security
  name: LaTeX Tools Domain Security
  slug: latex-tools-online-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: LaTeX Tools Vulnerability Disclosure
  slug: latex-tools-online-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: latex-tools-online
tags:
- OCR
- LaTeX
- PDF Extraction
- Math Tools
website: https://latex-tools.online/
---
