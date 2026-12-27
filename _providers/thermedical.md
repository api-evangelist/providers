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
  href: https://artifacts.apis.io/thermedical/llms/thermedical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thermedical-llms.txt
- group: other
  href: https://artifacts.apis.io/thermedical/hosts/thermedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thermedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/thermedical/vendors/thermedical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thermedical-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thermedical.co/privacypolicy
- group: auth
  href: https://artifacts.apis.io/thermedical/security/thermedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thermedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thermedical.co
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.thermedical.co
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Thermedical develops advanced cardiac ablation technologies, focusing on SERF (Stereotactic Electro‑magnetic Resonance‑guided) ablation solutions for ventricular tachycardia. The company provides a platform integrating medical devices, data analytics, and clinical workflow tools to improve patient outcomes in electrophysiology. Their offerings include hardware, software, and cloud services supporting procedure planning, execution, and post‑procedure monitoring. Thermedical aims to innovate in minimally invasive cardiac therapies, collaborating with hospitals and research institutions worldwide.
image: http://static1.squarespace.com/static/69d7d145f9d0ab7798c6c1d3/t/69f917d4a3f02b0fd13b1298/1777932244270/thermemedical_logo.jpg?format=1500w
layout: provider
modified: '2026-12-23'
name: Thermedical
nav: Providers
network: true
overview: Thermedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cardiac Ablation, Ventricular Tachycardia, and Thermal Ablation.
random_paper: 34
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thermedical Domain Security
  slug: thermedical-domain-security
  summary_line: TLSv1.3 · HSTS
slug: thermedical
tags:
- Cardiac Ablation
- Ventricular Tachycardia
- Thermal Ablation
website: https://www.thermedical.co
---
