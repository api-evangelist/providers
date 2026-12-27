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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MissCV provides an AI-powered CV evaluation service accessible via its website, but no public machine‑readable API specification was found.
  name: MissCV API
  slug: misscv-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/misscv-com/well-known/misscv-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/misscv-com-security.txt
- group: agent
  href: https://artifacts.apis.io/misscv-com/well-known/misscv-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/misscv-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/misscv-com/mcp/misscv-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/misscv-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/misscv-com/hosts/misscv-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/misscv-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/misscv-com/vendors/misscv-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/misscv-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/misscv-com/security/misscv-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/misscv-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://misscv.com/
- group: docs
  title: ''
  type: Documentation
  url: https://misscv.com/guia/
- group: company
  title: ''
  type: Blog
  url: https://misscv.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://misscv.com/terminos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://misscv.com/privacidad/
coverage:
  checked: '2026-11-18'
  detail: The provider's site returns HTML and blocks direct OpenAPI fetches, with no machine‑readable specification discovered.
  evidence:
  - status: 403
    url: https://misscv.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MissCV provides a free AI-powered CV evaluator that analyzes resumes, scores them for ATS compatibility, and offers actionable improvement suggestions. Users can upload their CVs and receive instant diagnostics without registration or payment, leveraging artificial intelligence to enhance job application success.
image: https://misscv.com/og/portada.png
layout: provider
mcp_servers:
- description: Remote MCP server at misscv.com.
  name: MissCV MCP Server
  slug: misscv-com-mcp-yml
modified: '2026-11-18'
name: MissCV
nav: Providers
network: true
overview: 'MissCV is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Resume, CV, and Free.


  MissCV''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 13.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.9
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
    developer_ergonomics: 11.6
    discoverability: 70.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MissCV Domain Security
  slug: misscv-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: misscv-com
tags:
- Company
- Artificial Intelligence
- Resume
- CV
- Free
website: https://misscv.com/
---
