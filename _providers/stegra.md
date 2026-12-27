---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/stegra/plans/stegra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stegra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stegra/rate-limits/stegra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stegra-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/stegra/security/stegra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stegra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stegra.com/en
- group: company
  title: ''
  type: Blog
  url: https://stegra.com/en/news-and-stories
- group: operate
  title: ''
  type: Support
  url: https://stegra.com/en/get-in-touch
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stegra.com/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stegraab
- group: build
  href: https://artifacts.apis.io/stegra/packages/stegra-packages.yml
  title: ''
  type: Packages
  url: packages/stegra-packages.yml
- group: agent
  href: https://artifacts.apis.io/stegra/llms/stegra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stegra-llms.txt
- group: other
  href: https://artifacts.apis.io/stegra/privacy/stegra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stegra-privacy-policy.yml
coverage:
  checked: '2026-08-29'
  detail: Stegra sells physical green steel, green iron and green hydrogen from its Boden plant under negotiated offtake agreements, and its Next.js site carries no developer, API or portal route at all — /openapi.json and /llms.txt answer 200 with the application's HTML shell because a catch-all route swallows unknown paths, while every /.well-known/ path returns a real 404.
  evidence:
  - status: 200
    url: https://stegra.com/openapi.json
  - status: 404
    url: https://stegra.com/.well-known/api-catalog
  - status: 404
    url: https://stegra.com/.well-known/agent-card.json
  - status: 200
    url: https://stegra.com/en/supplier-info
  reason: not-a-software-company
  state: none
created: '2026-08-29'
description: 'Stegra (formerly H2 Green Steel) is a Stockholm-headquartered industrial company, founded in 2020 and backed by Vargas Holding, building what it describes as Europe''s first large-scale near-zero-emission steel plant in Boden, northern Sweden. The 270-hectare Boden site integrates a giga-scale electrolyzer producing green hydrogen from renewable Nordic electricity, a direct-reduction plant making green iron without coking coal, and a downstream steel mill — a combination Stegra says cuts steelmaking emissions by roughly 95 percent versus the blast-furnace route. Its commercial products are green steel, green iron and green hydrogen, sold to automotive, construction and appliance customers. Stegra is a heavy-industry manufacturer rather than a software vendor: it operates no public developer portal, publishes no API documentation, and serves no machine-readable API contract. Its only public engineering surface is the stegraab GitHub organization, which maintains community Terraform
  providers and a tflint ruleset used for its own internal infrastructure.'
image: https://avatars.githubusercontent.com/u/133014282?v=4
layout: provider
modified: '2026-08-29'
name: Stegra
nav: Providers
network: true
overview: 'Stegra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Steel, Manufacturing, Green Hydrogen, and Energy.


  Stegra''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Stegra Plans Pricing
  plan_count: 0
  slug: stegra-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Stegra Rate Limits
  slug: stegra-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stegra/stegra-2026-09-02T160834.png
security:
- kind: domain-security
  name: Stegra Domain Security
  slug: stegra-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: stegra
tags:
- Company
- Steel
- Manufacturing
- Green Hydrogen
- Energy
- Sustainability
- Decarbonization
- Industrial
- Materials
- Sweden
website: https://stegra.com/en
---
