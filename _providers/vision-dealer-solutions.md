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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vision-dealer-solutions/llms/vision-dealer-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vision-dealer-solutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/vision-dealer-solutions/mcp/vision-dealer-solutions-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vision-dealer-solutions-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vision-dealer-solutions/well-known/vision-dealer-solutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vision-dealer-solutions-well-known.yml
- group: other
  href: https://artifacts.apis.io/vision-dealer-solutions/hosts/vision-dealer-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vision-dealer-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/vision-dealer-solutions/vendors/vision-dealer-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vision-dealer-solutions-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.visiondealersolutions.com/security
- group: auth
  href: https://artifacts.apis.io/vision-dealer-solutions/security/vision-dealer-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vision-dealer-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visiondealersolutions.com/
- group: company
  title: ''
  type: About
  url: https://www.visiondealersolutions.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.visiondealersolutions.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.visiondealersolutions.com/terms-of-service
coverage:
  checked: '2026-11-16'
  detail: The website provides no public API documentation or machine‑readable OpenAPI/Swagger files.
  evidence:
  - status: 200
    url: https://www.visiondealersolutions.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Vision Dealer Solutions provides digital F&I (Finance & Insurance) solutions for automotive dealerships, including menu tools, digital signatures, remote and virtual F&I, and reporting. Founded in 2002, the company serves over 3,000 dealerships, offering integrated software that streamlines the sales process, improves compliance, and boosts profitability. Their platform includes VisionMenu, vSignature, Remote F&I, Virtual F&I, Vision Report, and ComparePayment, aiming to modernize dealership operations with end‑to‑end digital workflows.
layout: provider
mcp_servers:
- description: Remote MCP server at www.visiondealersolutions.com.
  name: Vision Dealer Solutions MCP Server
  slug: vision-dealer-solutions-mcp-yml
modified: '2026-11-16'
name: Vision Dealer Solutions
nav: Providers
network: true
overview: Vision Dealer Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include F&I, Digital Signature, Dealership Tools, Remote Finance, and Reporting.
random_paper: 23
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.15
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vision Dealer Solutions Domain Security
  slug: vision-dealer-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vision-dealer-solutions
tags:
- F&I
- Digital Signature
- Dealership Tools
- Remote Finance
- Reporting
website: https://visiondealersolutions.com/
---
