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
  href: https://artifacts.apis.io/spekt-ch/llms/spekt-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spekt-ch-llms.txt
- group: other
  href: https://artifacts.apis.io/spekt-ch/hosts/spekt-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spekt-ch-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spekt.ch/datenschutz
- group: start
  title: ''
  type: Login
  url: https://dashboard.spekt.ch/login
- group: company
  title: ''
  type: Blog
  url: https://spekt.ch/blog
- group: auth
  href: https://artifacts.apis.io/spekt-ch/security/spekt-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spekt-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spekt.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://spekt.ch/beratung
- group: docs
  title: ''
  type: Documentation
  url: https://spekt.ch/schulung
- group: docs
  title: ''
  type: Documentation
  url: https://spekt.ch/raumplanung
coverage:
  checked: '2026-11-25'
  detail: SPEKTRUM provides consulting services and does not expose a public API.
  evidence:
  - status: 200
    url: https://spekt.ch/
  reason: not-a-software-company
  state: none
created: '2026-11-25'
description: SPEKTRUM provides AI consulting, spatial development, and urban planning services in Zurich, Switzerland. Founded in 2022, the company offers KI‑Beratung, KI‑Schulung, and Raumplanung solutions for municipalities, planning offices, and administrations, leveraging expertise from ETH Zürich. It focuses on integrating AI tools into spatial development projects, delivering consulting, training, and innovative mobility solutions.
image: https://spekt.ch/images/projekte/21_portrait_andreas.jpg
layout: provider
modified: '2026-11-25'
name: SPEKTRUM
nav: Providers
network: true
overview: 'SPEKTRUM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Consulting, Spatial-Development, and Urban Planning.


  SPEKTRUM''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SPEKTRUM Domain Security
  slug: spekt-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spekt-ch
tags:
- Company
- Artificial Intelligence
- Consulting
- Spatial-Development
- Urban Planning
website: https://spekt.ch/
---
