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
  href: https://artifacts.apis.io/metofico/hosts/metofico-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/metofico-hosts.yml
- group: other
  href: https://artifacts.apis.io/metofico/vendors/metofico-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/metofico-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.metofico.com/press
- group: auth
  href: https://artifacts.apis.io/metofico/security/metofico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metofico-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metofico.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://app.metofico.com/mcp
  - status: 200
    url: https://metofico.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Metofico provides TOMB‑AI, a platform that analyzes raw video to track animal movement and recognize behaviors without markers or keypoint labeling. The system can automatically score predefined behaviors, customize metrics, and export results, serving researchers who need high‑speed, hardware‑agnostic video analysis for multiple subjects and experimental setups.
image: http://static1.squarespace.com/static/65cbcf3e30804152bd849e09/t/6a9ac31aae07834760b9bbc1/1772731971732/brave_plcfGfYgiZ.png?format=1500w
layout: provider
modified: '2026-12-21'
name: Metofico
nav: Providers
network: true
overview: Metofico is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Animal Tracking, Behavior-Recognition, Video Analysis, AI Models, and Research Tools.
random_paper: 14
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 17.9
      score: 4.4
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Metofico Domain Security
  slug: metofico-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: metofico
tags:
- Animal Tracking
- Behavior-Recognition
- Video Analysis
- AI Models
- Research Tools
website: https://metofico.com/
---
