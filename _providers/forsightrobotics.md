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
  href: https://artifacts.apis.io/forsightrobotics/hosts/forsightrobotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forsightrobotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/forsightrobotics/vendors/forsightrobotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forsightrobotics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forsightrobotics.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://forsightrobotics.com/newsroom
- group: auth
  href: https://artifacts.apis.io/forsightrobotics/security/forsightrobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forsightrobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forsightrobotics.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.forsightrobotics.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Forsight Robotics Ltd. develops advanced robotic platforms for ophthalmic surgery, aiming to improve outcomes and accessibility of eye care worldwide. Leveraging AI, high‑precision robotics, and cognitive data analytics, the company’s JASPER™ platform automates key steps of cataract and other eye procedures. The team combines expertise in robotics, medical device engineering, and clinical ophthalmology to address the global vision crisis affecting billions. Forsight Robotics seeks to reduce surgical variability, enhance surgeon performance, and ultimately restore sight for patients across diverse markets.
image: https://cdn.prod.website-files.com/68960b35b5c3ae2ee39e6625/69022e05506aad141d296598_baner.png
layout: provider
modified: '2026-12-01'
name: Forsightrobotics
nav: Providers
network: true
overview: Forsightrobotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Healthcare, Medical Devices, Artificial Intelligence, and Ophthalmology.
random_paper: 19
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forsightrobotics/forsightrobotics-2026-12-08T210517.png
security:
- kind: domain-security
  name: Forsightrobotics Domain Security
  slug: forsightrobotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forsightrobotics
tags:
- Robotics
- Healthcare
- Medical Devices
- Artificial Intelligence
- Ophthalmology
website: https://forsightrobotics.com
---
