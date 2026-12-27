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
- description: Humolyte provides a patient-facing platform but does not expose a public developer API.
  name: Humolyte API
  slug: humolyte-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/humolyte/hosts/humolyte-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humolyte-hosts.yml
- group: other
  href: https://artifacts.apis.io/humolyte/vendors/humolyte-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humolyte-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.humolyte.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.humolyte.com/blog
- group: auth
  href: https://artifacts.apis.io/humolyte/security/humolyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humolyte-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humolyte.com/
coverage:
  checked: '2026-12-03'
  detail: Humolyte offers a patient support platform without a public developer API.
  evidence:
  - status: 200
    url: https://www.humolyte.com/
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: Humolyte provides free supplies of its medical food product HuMOLYTE to patients undergoing chemotherapy, aiming to alleviate side effects and improve quality of life. The company offers comprehensive cancer support resources, including FAQs, protocols, and a blog with educational content on various cancer types and treatments. It operates an online platform where patients can request supplies, learn about support programs, and connect with a team dedicated to oncology nutrition support.
image: http://static1.squarespace.com/static/670c61d5901f2d20b21c57ec/t/6a05185f6f770d2ebe706011/1778718815703/Humolyte+social+image.png?format=1500w
layout: provider
modified: '2026-12-03'
name: Humolyte
nav: Providers
network: true
overview: 'Humolyte is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Oncology, Nutrition, Medical-Food, and Patient Support.


  Humolyte''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humolyte/humolyte-2026-12-08T215438.png
security:
- kind: domain-security
  name: Humolyte Domain Security
  slug: humolyte-domain-security
  summary_line: TLSv1.3 · HSTS
slug: humolyte
tags:
- Healthcare
- Oncology
- Nutrition
- Medical-Food
- Patient Support
website: https://www.humolyte.com/
---
