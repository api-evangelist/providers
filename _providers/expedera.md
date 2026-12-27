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
  href: https://artifacts.apis.io/expedera/well-known/expedera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/expedera-well-known.yml
- group: other
  href: https://artifacts.apis.io/expedera/hosts/expedera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/expedera-hosts.yml
- group: other
  href: https://artifacts.apis.io/expedera/vendors/expedera-vendors.yml
  title: ''
  type: Vendors
  url: vendors/expedera-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.expedera.com/news/
- group: auth
  href: https://artifacts.apis.io/expedera/security/expedera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expedera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.expedera.com
- group: company
  title: ''
  type: Blog
  url: https://www.expedera.com/blog/category/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.expedera.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.expedera.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://www.expedera.com/contact-us/
coverage:
  checked: '2026-12-01'
  detail: No machine‑readable API contract was found at the provider's API host (https://api.expedera.com/openapi.json returned no response).
  evidence:
  - status: 0
    url: https://api.expedera.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Expedera designs and manufactures high‑performance neural processing units (NPUs) for AI inference across edge, mobile, automotive, data‑center, and industrial applications. Their Origin series delivers up to 90% processor utilization, deterministic performance, and low power‑per‑operation, enabling on‑device AI, autonomous driving, and high‑throughput data‑center workloads. Expedera also provides development tools, reference designs, and support for popular LLM and CNN models, targeting customers seeking efficient, scalable AI acceleration.
layout: provider
modified: '2026-12-01'
name: Expedera
nav: Providers
network: true
overview: 'Expedera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Inference, Neural Processor, NPU IP, Edge AI, and Automotive AI.


  Expedera''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 9.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Expedera Domain Security
  slug: expedera-domain-security
  summary_line: TLSv1.3 · DMARC
slug: expedera
tags:
- Inference
- Neural Processor
- NPU IP
- Edge AI
- Automotive AI
- Data Center AI
- Mobile AI
- Industrial AI
website: https://www.expedera.com
---
