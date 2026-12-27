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
- description: API surface not documented publicly.
  name: Vannahealth API
  slug: vannahealth-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/vannahealth/hosts/vannahealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vannahealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/vannahealth/vendors/vannahealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vannahealth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vannahealth/security/vannahealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vannahealth-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vanna.health/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.vanna.health
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://vanna.health
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vanna Health provides personalized, community‑based care for individuals navigating mental, physical, and social health journeys. Operating in Arizona, Indiana, and New York, they connect members to healthcare and community resources, emphasizing inclusive care at scale and fostering long, healthy lives through purpose, belonging, and supportive coaching.
image: https://cdn.prod.website-files.com/63b7cf61823a1e424f204949/6b135230b3da4d52bc4236f4_ogimage-v1.png
layout: provider
modified: '2026-12-24'
name: Vannahealth
nav: Providers
network: true
overview: Vannahealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Community, Mental Health, Physical Health, and Social Care.
random_paper: 2
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vannahealth Domain Security
  slug: vannahealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vannahealth
tags:
- Healthcare
- Community
- Mental Health
- Physical Health
- Social Care
website: https://www.vanna.health
---
