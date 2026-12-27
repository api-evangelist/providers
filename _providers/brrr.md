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
api_count: 1
apis:
- description: API surface not discovered; no machine-readable contract found.
  name: brrr API
  slug: brrr-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/brrr/hosts/brrr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brrr-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.brrr.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.brrr.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/brrr/security/brrr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brrr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brrr.com
- group: company
  title: ''
  type: About
  url: https://www.brrr.com/who-we-are/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brrr.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/brrr/privacy/brrr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brrr-privacy-policy.yml
coverage:
  checked: '2026-10-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on api.brrr.com or www.brrr.com.
  evidence:
  - status: 0
    url: https://api.brrr.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Brrr is a fashion‑tech company that creates cooling performance fabrics using its proprietary Triple Chill Effect™ technology. The fabrics draw heat and moisture away from the skin, providing continuous cooling for everyday wear. Brrr offers a range of products, including the brrr° Pro line with micro‑mineral enhancements and recycled polyester blends, and provides custom fabric development for clients.
image: https://www.brrr.com/wp-content/uploads/2024/05/cooling-minerals.png
layout: provider
modified: '2026-10-06'
name: Brrr
nav: Providers
network: true
overview: 'Brrr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion Tech, Cooling Fabric, Sustainable, and Custom Fabric.


  Brrr''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brrr/brrr-2026-11-03T122702.png
security:
- kind: domain-security
  name: Brrr Domain Security
  slug: brrr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brrr
tags:
- Company
- Fashion Tech
- Cooling Fabric
- Sustainable
- Custom Fabric
website: https://www.brrr.com
---
