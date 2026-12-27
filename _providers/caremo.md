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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/caremo/llms/caremo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caremo-llms.txt
- group: other
  href: https://artifacts.apis.io/caremo/hosts/caremo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caremo-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caremo.net/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://caremo.net/blog/
- group: auth
  href: https://artifacts.apis.io/caremo/security/caremo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caremo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caremo.net
- group: other
  href: https://artifacts.apis.io/caremo/privacy/caremo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caremo-privacy-policy.yml
coverage:
  checked: '2026-10-07'
  detail: Caremo provides home caregiving services and does not expose a software API.
  evidence:
  - status: 0
    url: https://api.caremo.net
  reason: not-a-software-company
  state: none
created: '2026-10-07'
description: Caremo is a private in‑home caregiving company owned by Four Vanguards LLC, providing personalized nursing, therapy, and companion services to seniors and post‑operative patients in the San Mateo County area. Founded in 2018, CareMo emphasizes compassionate, family‑like care, offering customized care plans, 24‑hour support, and a range of specialized services such as stroke recovery, Alzheimer’s care, and COVID‑19 rehabilitation. The company’s mission is to make clients feel loved, valued, and well‑cared for through high‑quality, affordable home health solutions.
layout: provider
modified: '2026-10-07'
name: Caremo
nav: Providers
network: true
overview: 'Caremo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Care, Caregiving, Senior Care, and Therapy.


  Caremo''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 6.7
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
screenshot: https://apis.io/screenshots/caremo/caremo-2026-11-03T123336.png
security:
- kind: domain-security
  name: Caremo Domain Security
  slug: caremo-domain-security
  summary_line: TLSv1.3
slug: caremo
tags:
- Company
- Home Care
- Caregiving
- Senior Care
- Therapy
- California
website: https://caremo.net
---
