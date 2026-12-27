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
- description: API reference for Lunara Astro services
  name: Lunara Astro API
  slug: lunara-astro-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/lunaraastro-com/llms/lunaraastro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lunaraastro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lunaraastro-com/mcp/lunaraastro-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lunaraastro-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/lunaraastro-com/hosts/lunaraastro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lunaraastro-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lunaraastro.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lunaraastro.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://lunaraastro.com/blog
- group: auth
  href: https://artifacts.apis.io/lunaraastro-com/security/lunaraastro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lunaraastro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lunaraastro.com/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite API reference page.
  evidence:
  - status: 404
    url: https://lunaraastro.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Lunara Astro provides free, accurate astrology tools including a natal chart calculator, compatibility analysis, and daily horoscopes. Powered by the Swiss Ephemeris, the platform offers instant, sign‑up‑free insights into users' cosmic blueprint, supporting a wide range of zodiac‑related queries with a focus on privacy and user-friendly design.
image: https://lunaraastro.com/birth-chart-hero.webp
layout: provider
mcp_servers:
- description: Remote MCP server at lunaraastro.com.
  name: Lunara Astro MCP Server
  slug: lunaraastro-com-mcp-yml
modified: '2026-11-17'
name: Lunara Astro
nav: Providers
network: true
overview: 'Lunara Astro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Astrology, Birth Chart, and Compatibility.


  Lunara Astro''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.87
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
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
screenshot: https://apis.io/screenshots/lunaraastro-com/lunaraastro-com-2026-12-08T225535.png
security:
- kind: domain-security
  name: Lunara Astro Domain Security
  slug: lunaraastro-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lunaraastro-com
tags:
- Company
- Astrology
- Birth Chart
- Compatibility
website: https://lunaraastro.com/
---
