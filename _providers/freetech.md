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
  href: https://artifacts.apis.io/freetech/hosts/freetech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freetech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/freetech/security/freetech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freetech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freetechfornonprofits.org
coverage:
  checked: '2026-12-02'
  detail: Freetech provides nonprofit services and does not expose a software API.
  evidence:
  - status: 200
    url: https://freetechfornonprofits.org
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Resourceful Nonprofit, also known as Free Tech for Nonprofits, is a registered 501(c)3 nonprofit founded in 2016. It provides free or low‑cost technology tools, training, and resources to other nonprofit organizations, aiming to free up human time for mission‑critical work. The organization offers a wide range of services including technology consulting, software reviews, hardware recommendations, and educational workshops to help nonprofits increase efficiency and impact.
image: https://i0.wp.com/freetechfornonprofits.org/wp-content/uploads/2020/01/shutterstock_171894914-4.jpg?fit=1200%2C675&ssl=1
layout: provider
modified: '2026-12-02'
name: Freetech
nav: Providers
network: true
overview: Freetech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Technology, Free Resources, Education, and Community.
random_paper: 38
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.39
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freetech/freetech-2026-12-08T210807.png
security:
- kind: domain-security
  name: Freetech Domain Security
  slug: freetech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freetech
tags:
- Non-Profit
- Technology
- Free Resources
- Education
- Community
website: https://freetechfornonprofits.org
---
