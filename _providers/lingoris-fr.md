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
- description: API documentation for Lingoris translation services.
  name: Lingoris API
  slug: lingoris-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/lingoris-fr/llms/lingoris-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lingoris-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/lingoris-fr/mcp/lingoris-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lingoris-fr-mcp.yml
- group: other
  href: https://artifacts.apis.io/lingoris-fr/hosts/lingoris-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lingoris-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/lingoris-fr/vendors/lingoris-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lingoris-fr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lingoris.fr/mentions-legales
- group: docs
  title: ''
  type: Documentation
  url: https://www.lingoris.fr/guides
- group: auth
  href: https://artifacts.apis.io/lingoris-fr/security/lingoris-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lingoris-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lingoris.fr/
coverage:
  checked: '2026-11-17'
  detail: The provider's documentation pages are human‑readable HTML with no published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.lingoris.fr/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Lingoris provides fast, certified French sworn translation services for official documents. Operating since 2017, it handles over 30,000 documents annually, offering translations in 100+ languages with a 24‑hour delivery guarantee or a refund. The service is GDPR‑compliant, storing source documents for only 90 days, and is backed by Visamundi.
image: https://www.lingoris.fr/api/og?title=Traduction%20asserment%C3%A9e%20fran%C3%A7aise%20en%2024%20h
layout: provider
mcp_servers:
- description: Remote MCP server at www.lingoris.fr.
  name: Lingoris MCP Server
  slug: lingoris-fr-mcp-yml
modified: '2026-11-17'
name: Lingoris
nav: Providers
network: true
overview: 'Lingoris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Lingoris'' developer surface includes documentation and 7 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lingoris-fr/lingoris-fr-2026-12-08T224809.png
security:
- kind: domain-security
  name: Lingoris Domain Security
  slug: lingoris-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lingoris-fr
tags:
- Company
website: https://lingoris.fr/
---
