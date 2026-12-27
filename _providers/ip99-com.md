---
access_model:
  confidence: low
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ip99-com/plans/ip99-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ip99-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ip99-com/llms/ip99-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ip99-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ip99-com/mcp/ip99-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ip99-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ip99-com/well-known/ip99-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ip99-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ip99-com/hosts/ip99-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ip99-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ip99.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://ip99.com/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ip99.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ip99.com/en/pricing
- group: auth
  href: https://artifacts.apis.io/ip99-com/security/ip99-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ip99-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ip99.com/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.ip99.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: IP99 provides IP risk lookup services, offering real‑time risk scores, proxy/VPN detection, passive DNS history, certificate transparency data, and phone‑number risk profiling. The platform delivers both cloud‑based API access and self‑hosted deployments, enabling organizations to assess IP address reputation, detect malicious infrastructure, and enrich security telemetry with up‑to‑date threat intelligence.
layout: provider
mcp_servers:
- description: Remote MCP server at ip99.com.
  name: IP99 MCP Server
  slug: ip99-com-mcp-yml
modified: '2026-11-12'
name: IP99
nav: Providers
network: true
overview: 'IP99 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include IP risk, Geolocation, Phone-number risk, Passive DNS, and Certificate Transparency.


  IP99''s developer surface includes sandbox, pricing, and 9 more developer resources.'
plans:
- name: IP99 Plans Pricing
  plan_count: 4
  slug: ip99-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 17.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 17.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ip99-com/ip99-com-2026-12-08T221206.png
security:
- kind: domain-security
  name: IP99 Domain Security
  slug: ip99-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ip99-com
tags:
- IP risk
- Geolocation
- Phone-number risk
- Passive DNS
- Certificate Transparency
- Self-Hosted
website: https://ip99.com/
---
