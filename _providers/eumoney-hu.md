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
- description: Magyar uniós pályázatok, feltételek, összegek és útmutatók forrásolt keresője.
  name: EU Money MCP API
  slug: eu-money-mcp-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/eumoney-hu/llms/eumoney-hu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eumoney-hu-llms.txt
- group: agent
  href: https://artifacts.apis.io/eumoney-hu/mcp/eumoney-hu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eumoney-hu-mcp.yml
- group: other
  href: https://artifacts.apis.io/eumoney-hu/hosts/eumoney-hu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eumoney-hu-hosts.yml
- group: other
  href: https://artifacts.apis.io/eumoney-hu/vendors/eumoney-hu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eumoney-hu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eumoney-hu/security/eumoney-hu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eumoney-hu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eumoney.hu/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eumoney.hu/felhasznalasi-feltetelek
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eumoney.hu/adatkezeles
- group: start
  title: ''
  type: SignUp
  url: https://eumoney.hu/fiokom
- group: commercial
  href: https://artifacts.apis.io/eumoney-hu/terms/eumoney-hu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eumoney-hu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eumoney-hu/privacy/eumoney-hu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eumoney-hu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eumoney-hu/eligibility/eumoney-hu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eumoney-hu-eligibility.yml
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is published; only a human‑readable MCP documentation page exists.
  evidence:
  - status: 404
    url: https://eumoney.hu/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: EU Money provides a free, automated company analysis and EU grant pre‑qualification service. It aggregates grant information, creates a report‑based preliminary financial diagnosis, operates a grant‑watcher, and facilitates expert contact. Some features require registration. The results are informational and do not constitute a funding decision or comprehensive legal, tax, accounting, financial or grant advice.
image: https://eumoney.hu/eu-money-og-cegelemzes-20261022.png
layout: provider
mcp_servers:
- description: Remote MCP server at eumoney.hu.
  name: EU Money MCP Server
  slug: eumoney-hu-mcp-yml
modified: '2026-11-07'
name: EU Money
nav: Providers
network: true
overview: 'EU Money is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Grants, EU, Business, and Analytics.


  EU Money''s developer surface includes signup flow and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EU Money Domain Security
  slug: eumoney-hu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eumoney-hu
tags:
- Fintech
- Grants
- EU
- Business
- Analytics
website: https://eumoney.hu/
---
