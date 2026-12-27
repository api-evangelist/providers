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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/sekilo/hosts/sekilo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sekilo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sekilo/security/sekilo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sekilo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sekilo.com/en/
coverage:
  checked: '2026-12-23'
  detail: Sekilo is an Indonesian poultry distribution and processing company whose only web presence is a WordPress marketing site at sekilo.com (sitemap lists just the home and /en/ pages, no docs, pricing or legal pages) and api.sekilo.com does not resolve in DNS; the only JSON surface is the stock WordPress /wp-json/ CMS endpoint, not a developer program.
  evidence:
  - status: 200
    url: https://sekilo.com/en/
  - status: 200
    url: https://sekilo.com/sitemap_index.xml
  - status: 200
    url: https://sekilo.com/wp-json/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sekilo (Sekilo Indonesia) is a Y Combinator-backed Indonesian startup in poultry distribution and processing for the middle-downstream food service industry, supplying catering SMEs, hotel and restaurant chains, e-grocery startups and processed-meat factories with Halal- and NKF-certified chicken, custom cuts, marination, repackaging and nationwide delivery across Indonesia. It publishes no public developer program or API; its website is a WordPress marketing site.
image: https://sekilo.com/wp-content/uploads/2023/12/android-chrome-512x512-1.png
layout: provider
modified: '2026-12-23'
name: Sekilo
nav: Providers
network: true
overview: Sekilo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Poultry, Food Distribution, Food Processing, and Supply Chain.
random_paper: 7
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sekilo Domain Security
  slug: sekilo-domain-security
  summary_line: TLSv1.3
slug: sekilo
tags:
- Company
- Poultry
- Food Distribution
- Food Processing
- Supply Chain
- Indonesia
- Y Combinator
website: https://sekilo.com/en/
---
