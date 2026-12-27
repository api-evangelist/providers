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
  href: https://artifacts.apis.io/green-life-farms/hosts/green-life-farms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/green-life-farms-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greenlifefarms.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.greenlifefarms.com/blog/
- group: auth
  href: https://artifacts.apis.io/green-life-farms/security/green-life-farms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/green-life-farms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.greenlifefarms.com
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.greenlifefarms.com despite probing common spec URLs.
  evidence:
  - status: no-response
    url: https://api.greenlifefarms.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Green Life Farms is a premium produce supplier based in Indio, CA, dedicated to safety, sustainability, and quality. They grow and export over 20 varieties of fresh fruits, vegetables, herbs, and seasonal produce, employing drip‑irrigation to conserve water and stringent food‑safety standards. Their mission emphasizes environmentally conscious farming, international distribution, and delivering high‑quality, safe produce to consumers worldwide.
image: https://www.greenlifefarms.com/app/uploads/2024/12/cropped-IMG-20181201-WA0000-2.jpg
layout: provider
modified: '2026-12-02'
name: Green Life Farms
nav: Providers
network: true
overview: 'Green Life Farms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Produce, Sustainability, and Food Safety.


  Green Life Farms'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/green-life-farms/green-life-farms-2026-12-08T213220.png
security:
- kind: domain-security
  name: Green Life Farms Domain Security
  slug: green-life-farms-domain-security
  summary_line: TLSv1.3
slug: green-life-farms
tags:
- Company
- Agriculture
- Produce
- Sustainability
- Food Safety
- Export
website: https://www.greenlifefarms.com
---
