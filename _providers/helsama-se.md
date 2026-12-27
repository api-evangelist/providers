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
- description: Read-only MCP server for Helsama providing product, shop policies, FAQ, knowledge base and open lab data.
  name: Helsama MCP
  slug: helsama-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/helsama-se/security/helsama-se-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/helsama-se-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/helsama-se/llms/helsama-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helsama-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/helsama-se/mcp/helsama-se-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/helsama-se-mcp.yml
- group: auth
  href: https://artifacts.apis.io/helsama-se/well-known/helsama-se-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/helsama-se-security.txt
- group: agent
  href: https://artifacts.apis.io/helsama-se/well-known/helsama-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helsama-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/helsama-se/hosts/helsama-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helsama-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/helsama-se/vendors/helsama-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helsama-se-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helsama.se/affiliate/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helsama.se/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/helsama-se/security/helsama-se-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/helsama-se-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/helsama-se/security/helsama-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helsama-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helsama.se/
- group: company
  title: ''
  type: About
  url: https://helsama.se/about/
- group: company
  title: ''
  type: Blog
  url: https://helsama.se/blog/
- group: operate
  title: ''
  type: Contact
  url: https://helsama.se/contact/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found; only MCP JSON is available.
  evidence:
  - status: 200
    url: https://helsama.se/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Helsama är Skandinaviens enda CBD‑hampa, odlad på Gotland under Nordens långa sommardagar. Företaget erbjuder högkvalitativ CBD‑produkt med tredjepartsanalyser som visar 8,83 % CBDA jämfört med 6,64 % i italiensk jämförelse. Verksamheten drivs av Helsama OÜ med filial i Sverige, registrerad under org‑nr 516414‑1961.
image: https://helsama.se/assets/helsama-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at helsama.se.
  name: Helsama MCP Server
  slug: helsama-se-mcp-yml
modified: '2026-11-11'
name: Helsama
nav: Providers
network: true
overview: 'Helsama is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CBD, Agriculture, Sweden, Hemp, and Health.


  Helsama''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 12.1
      score: 19.4
      weight: 0.15
    base: 11.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helsama-se/helsama-se-2026-12-08T214331.png
security:
- kind: domain-security
  name: Helsama Domain Security
  slug: helsama-se-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Helsama Vulnerability Disclosure
  slug: helsama-se-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: helsama-se
tags:
- CBD
- Agriculture
- Sweden
- Hemp
- Health
website: https://helsama.se/
---
