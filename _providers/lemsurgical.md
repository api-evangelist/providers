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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lemsurgical/llms/lemsurgical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lemsurgical-llms.txt
- group: agent
  href: https://artifacts.apis.io/lemsurgical/well-known/lemsurgical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lemsurgical-well-known.yml
- group: other
  href: https://artifacts.apis.io/lemsurgical/hosts/lemsurgical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lemsurgical-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lemsurgical/security/lemsurgical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemsurgical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lemsurgical.com/
- group: operate
  title: ''
  type: Contact
  url: https://lemsurgical.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/90404791
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iubenda.com/terms-and-conditions/90404791
coverage:
  checked: '2026-12-05'
  detail: The main site renders pages via JavaScript and returns HTML shells for spec URLs, preventing machine‑readable contract discovery.
  evidence:
  - status: 404
    url: https://lemsurgical.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: LEM Surgical develops next‑generation robotic surgical systems that aim to improve precision, reduce invasiveness, and enhance surgeon ergonomics. Their platform integrates advanced imaging, AI‑driven guidance, and modular instrument control to support a wide range of minimally invasive procedures. The company emphasizes regulatory compliance, clinical validation, and partnerships with leading hospitals to bring innovative technology to operating rooms worldwide.
image: https://lemsurgical.com/wp-content/uploads/2025/02/Dynamis-from-LEM-Surgical.png
layout: provider
modified: '2026-12-05'
name: Lemsurgical
nav: Providers
network: true
overview: Lemsurgical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Surgical, Medical Devices, and Artificial Intelligence.
random_paper: 16
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lemsurgical/lemsurgical-2026-12-08T224350.png
security:
- kind: domain-security
  name: Lemsurgical Domain Security
  slug: lemsurgical-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lemsurgical
tags:
- Company
- Robotics
- Surgical
- Medical Devices
- Artificial Intelligence
website: https://lemsurgical.com/
---
