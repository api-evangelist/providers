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
- group: agent
  href: https://artifacts.apis.io/lingrove/llms/lingrove-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lingrove-llms.txt
- group: other
  href: https://artifacts.apis.io/lingrove/hosts/lingrove-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lingrove-hosts.yml
- group: other
  href: https://artifacts.apis.io/lingrove/vendors/lingrove-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lingrove-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ekoa.design/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://ekoa.design/blog/
- group: auth
  href: https://artifacts.apis.io/lingrove/security/lingrove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lingrove-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ekoa.design
coverage:
  checked: '2026-12-06'
  detail: Lingrove provides sustainable wall covering materials and does not expose a software API.
  evidence:
  - status: 200
    url: https://ekoa.design
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: Lingrove, operating under the brand Ekoa, develops sustainable flax‑based wall coverings and veneers for commercial interiors. The company creates high‑performance, bio‑based materials that replace traditional wood and synthetic composites, offering durability, stain resistance, and low environmental impact. Ekoa products are used in hospitality, healthcare, and workplace projects, emphasizing renewable resources and indoor air quality.
layout: provider
modified: '2026-12-05'
name: Lingrove
nav: Providers
network: true
overview: 'Lingrove is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainable Materials, Interior Design, Wall Coverings, and Bio-based Products.


  Lingrove''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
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
screenshot: https://apis.io/screenshots/lingrove/lingrove-2026-12-08T224808.png
security:
- kind: domain-security
  name: Lingrove Domain Security
  slug: lingrove-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lingrove
tags:
- Company
- Sustainable Materials
- Interior Design
- Wall Coverings
- Bio-based Products
website: https://ekoa.design
---
