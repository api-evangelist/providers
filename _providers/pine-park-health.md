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
  href: https://artifacts.apis.io/pine-park-health/hosts/pine-park-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pine-park-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/pine-park-health/vendors/pine-park-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pine-park-health-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.pineparkhealth.com/login
- group: auth
  href: https://artifacts.apis.io/pine-park-health/security/pine-park-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pine-park-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pineparkhealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pineparkhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pineparkhealth.com/terms-and-conditions
- group: operate
  title: ''
  type: Contact
  url: https://www.pineparkhealth.com/contact
coverage:
  checked: '2026-12-19'
  detail: No OpenAPI or other machine‑readable contract was found at the API host.
  evidence:
  - status: 404
    url: https://api.pineparkhealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Pine Park Health provides value‑based primary care services focused on senior living communities. It delivers in‑home medical care through board‑certified physicians, nurse practitioners and care teams, aiming to improve health outcomes, reduce hospital visits, and enhance quality of life for older adults. The company offers comprehensive primary care, chronic disease management, and coordinated specialist referrals, all tailored to the needs of seniors in assisted‑living settings.
image: https://cdn.prod.website-files.com/5fd2b81fa8ede56efeece238/63747e172d8df21b02e6b80c_Home.png
layout: provider
modified: '2026-12-19'
name: Pine Park Health
nav: Providers
network: true
overview: Pine Park Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Primary Care, In-Home Care, Senior Living, Medicare, and Urgent Care.
random_paper: 18
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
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
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pine Park Health Domain Security
  slug: pine-park-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pine-park-health
tags:
- Primary Care
- In-Home Care
- Senior Living
- Medicare
- Urgent Care
- Community Coordination
website: https://www.pineparkhealth.com/
---
