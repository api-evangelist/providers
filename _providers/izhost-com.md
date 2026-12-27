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
  score: 2.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/izhost-com/llms/izhost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/izhost-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/izhost-com/mcp/izhost-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/izhost-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/izhost-com/hosts/izhost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/izhost-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://izhost.com/en/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://izhost.com/en/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/izhost-com/security/izhost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/izhost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://izhost.com/
coverage:
  checked: '2026-11-12'
  detail: No public API documentation or machine‑readable contract was found for IzHost.
  evidence:
  - status: 404
    url: https://izhost.com/openapi.json
  - status: 302
    url: https://api.izhost.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: IzHost is a Turkish cloud services provider offering a wide range of solutions including virtual servers, dedicated servers, co-location, web hosting, cloud DNS, email services, security solutions such as firewalls and anti‑malware, SSL certificates, backup and disaster recovery, and consulting. The company targets corporate customers with scalable infrastructure, managed services, and specialized tools like IzGuard, ADManager, and IzLog for security and logging.
image: https://izhost.com/images/logos/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.izhost.com.
  name: IzHost MCP Server
  slug: izhost-com-mcp-yml
modified: '2026-11-12'
name: IzHost
nav: Providers
network: true
overview: IzHost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Hosting, Security, DNS, and Email.
random_paper: 37
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/izhost-com/izhost-com-2026-12-08T221504.png
security:
- kind: domain-security
  name: IzHost Domain Security
  slug: izhost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: izhost-com
tags:
- Cloud
- Hosting
- Security
- DNS
- Email
website: https://izhost.com/
---
