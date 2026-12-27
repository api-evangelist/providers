---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ocolta provides on‑device document‑integrity checking via browser‑based tools and AI‑enhanced reviews. The API is documented on the website but no machine‑readable contract was found.
  name: Ocolta API
  slug: ocolta-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ocolta-com/plans/ocolta-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ocolta-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ocolta-com/llms/ocolta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ocolta-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ocolta-com/mcp/ocolta-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ocolta-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ocolta-com/well-known/ocolta-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ocolta-com-security.txt
- group: auth
  href: https://artifacts.apis.io/ocolta-com/well-known/ocolta-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ocolta-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/ocolta-com/well-known/ocolta-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ocolta-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ocolta-com/hosts/ocolta-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ocolta-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ocolta-com/vendors/ocolta-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ocolta-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ocolta.com/security
- group: docs
  title: ''
  type: Documentation
  url: https://ocolta.com/guides
- group: auth
  href: https://artifacts.apis.io/ocolta-com/security/ocolta-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ocolta-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ocolta-com/security/ocolta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocolta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ocolta.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://ocolta.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ocolta.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ocolta.com/legal/privacy
created: '2026-11-19'
description: Ocolta provides on‑device document‑integrity checking for bank statements, paystubs and other financial PDFs. Its free Integrity Scan runs entirely in the browser, ensuring no file data leaves the user’s device. Paid AI‑enhanced Deep Review adds advanced analysis for landlords, property managers, lenders and fraud‑prevention teams. Ocola’s tools detect editing traces, arithmetic inconsistencies, and generator fingerprints, helping organizations verify income evidence without exposing sensitive data.
image: https://ocolta.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.ocolta.com.
  name: Ocolta MCP Server
  slug: ocolta-com-mcp-yml
modified: '2026-11-19'
name: Ocolta
nav: Providers
network: true
overview: 'Ocolta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Document Integrity, Fintech, PDFAnalysis, and Fraud Prevention.


  Ocolta''s developer surface includes documentation, pricing, and 14 more developer resources.'
plans:
- name: Ocolta Plans Pricing
  plan_count: 7
  slug: ocolta-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 20.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ocolta Domain Security
  slug: ocolta-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ocolta Vulnerability Disclosure
  slug: ocolta-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ocolta-com
tags:
- Company
- Document Integrity
- Fintech
- PDFAnalysis
- Fraud Prevention
website: https://ocolta.com/
---
