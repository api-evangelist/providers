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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/studionatali-ricany-cz/llms/studionatali-ricany-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/studionatali-ricany-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/studionatali-ricany-cz/mcp/studionatali-ricany-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/studionatali-ricany-cz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/studionatali-ricany-cz/well-known/studionatali-ricany-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/studionatali-ricany-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/studionatali-ricany-cz/hosts/studionatali-ricany-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/studionatali-ricany-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/studionatali-ricany-cz/vendors/studionatali-ricany-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/studionatali-ricany-cz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/studionatali-ricany-cz/security/studionatali-ricany-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studionatali-ricany-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://studionatali-ricany.cz/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://studionatali-ricany.cz/zpracovani-udaju
- group: commercial
  title: ''
  type: TermsOfService
  url: https://studionatali-ricany.cz/obchodni-podminky
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://studionatali-ricany.cz/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: Studio Natali is a hair salon located in Říčany, Czech Republic, offering personalized haircuts, styling, coloring, and treatments with a focus on natural, sustainable techniques. Founded by Vilma Strakatá, the salon emphasizes a calm environment, professional K‑Time hair cosmetics, and convenient online reservation. It serves women, men, and children, providing services such as cuts, styling, coloring, and hair care, while ensuring data protection and transparent pricing.
image: https://studionatali-ricany.cz/images/hero.png
layout: provider
mcp_servers:
- description: Remote MCP server at studionatali-ricany.cz.
  name: Studio Natali MCP Server
  slug: studionatali-ricany-cz-mcp-yml
modified: '2026-11-25'
name: Studio Natali
nav: Providers
network: true
overview: Studio Natali is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hair Salon, Beauty, Czech Republic, Personal Care, and Sustainable.
random_paper: 14
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 7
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
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Studio Natali Domain Security
  slug: studionatali-ricany-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: studionatali-ricany-cz
tags:
- Hair Salon
- Beauty
- Czech Republic
- Personal Care
- Sustainable
website: https://studionatali-ricany.cz/
---
