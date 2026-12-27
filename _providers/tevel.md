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
  href: https://artifacts.apis.io/tevel/hosts/tevel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tevel-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tevel-tech.com/home/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tevel-tech.com/home/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.tevel-tech.com/team/
- group: company
  title: ''
  type: Blog
  url: https://www.tevel-tech.com/blog/
- group: auth
  href: https://artifacts.apis.io/tevel/security/tevel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tevel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tevel-tech.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://accounts.tevel-tech.com/api/mcp
  - status: 200
    url: https://tevel-tech.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Tevel develops AI‑powered autonomous flying robots that harvest fruit in orchards worldwide. By leveraging computer‑vision, precision navigation, and lightweight drone technology, Tevel’s solutions address labor shortages and increase yield efficiency for growers in Israel, Italy, France, the United States, Chile, Argentina and beyond. The platform integrates with farm management systems, offering real‑time analytics, automated scheduling, and scalable deployment across diverse crop types, aiming to transform modern agriculture through sustainable, high‑tech harvesting.
image: https://www.tevel-tech.com/wp-content/uploads/2022/10/Frame-48095552.png
layout: provider
modified: '2026-12-17'
name: Tevel
nav: Providers
network: true
overview: 'Tevel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Robotics, Artificial Intelligence, and Fruit Harvest.


  Tevel''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.09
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tevel Domain Security
  slug: tevel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tevel
tags:
- Company
- Agriculture
- Robotics
- Artificial Intelligence
- Fruit Harvest
website: https://tevel-tech.com
---
