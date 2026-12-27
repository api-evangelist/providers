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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hlpy.co/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://hlpy.co/en/press
- group: other
  href: https://artifacts.apis.io/hlpy/hosts/hlpy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hlpy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hlpy/security/hlpy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hlpy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hlpy.co
coverage:
  checked: '2026-12-03'
  detail: The provider's website does not expose any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.hlpy.co/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hlpy provides digital roadside assistance services for motor vehicles, offering self‑service problem resolution, on‑site repairs, emergency EV charging, and comprehensive support for various vehicle types. The platform enables users to request help via a web portal, delivering fast, reliable assistance while emphasizing safety, convenience, and modern digital workflows.
image: https://hlpy.co/img/94288897-8b0b-47bf-a189-7b630149de62/tow.png?fm=jpg&q=80&fit=crop&w=900&h=470&crop=72%2C64%2C0%2C0
layout: provider
modified: '2026-12-03'
name: Hlpy
nav: Providers
network: true
overview: Hlpy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Roadside Assistance, Digital Services, Vehicle Support, and Emergency Charging.
random_paper: 5
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/hlpy/hlpy-2026-12-08T214822.png
security:
- kind: domain-security
  name: Hlpy Domain Security
  slug: hlpy-domain-security
  summary_line: TLSv1.2 · DMARC
slug: hlpy
tags:
- Company
- Roadside Assistance
- Digital Services
- Vehicle Support
- Emergency Charging
website: https://hlpy.co
---
