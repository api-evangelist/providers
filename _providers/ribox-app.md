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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ribox provides a suite of free online tools and exposes an API at /api.
  name: Ribox API
  slug: ribox-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/ribox-app/security/ribox-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ribox-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ribox-app/llms/ribox-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ribox-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/ribox-app/mcp/ribox-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ribox-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ribox-app/well-known/ribox-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ribox-app-security.txt
- group: agent
  href: https://artifacts.apis.io/ribox-app/well-known/ribox-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ribox-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/ribox-app/hosts/ribox-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ribox-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/ribox-app/vendors/ribox-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ribox-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ribox.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ribox.app/privacy/
- group: auth
  href: https://artifacts.apis.io/ribox-app/security/ribox-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ribox-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ribox-app/security/ribox-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ribox-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ribox.app/
created: '2026-11-23'
description: Ribox provides a suite of free online tools for image, PDF, video, QR code, and text processing that run entirely in the browser. Files are processed locally on the user’s device using JavaScript and WebAssembly, ensuring no uploads to servers. The service is created by EGORA Digital, a digital studio focused on privacy‑first web applications. Ribox aims to offer instant, one‑click utilities without data collection, supporting multiple languages and open‑source principles.
image: https://ribox.app/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at ribox.app.
  name: EGORA Digital MCP Server
  slug: ribox-app-mcp-yml
modified: '2026-11-23'
name: EGORA Digital
nav: Providers
network: true
overview: EGORA Digital is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tools, Privacy, Web App, and Open Source.
random_paper: 34
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EGORA Digital Domain Security
  slug: ribox-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: EGORA Digital Vulnerability Disclosure
  slug: ribox-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ribox-app
tags:
- Company
- Tools
- Privacy
- Web App
- Open Source
website: https://ribox.app/
---
