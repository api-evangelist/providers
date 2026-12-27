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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/surgscience/llms/surgscience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surgscience-llms.txt
- group: other
  href: https://artifacts.apis.io/surgscience/a2a/surgscience-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/surgscience-a2a.yml
- group: agent
  href: https://artifacts.apis.io/surgscience/well-known/surgscience-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surgscience-well-known.yml
- group: other
  href: https://artifacts.apis.io/surgscience/hosts/surgscience-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/surgscience-hosts.yml
- group: other
  href: https://artifacts.apis.io/surgscience/vendors/surgscience-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/surgscience-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://surgicalscience.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://surgicalscience.com/news/
- group: auth
  href: https://artifacts.apis.io/surgscience/security/surgscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surgscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surgicalscience.com
created: '2026-12-22'
description: Surgical Science develops and supplies evidence‑based medical simulation hardware and software for healthcare professionals. It offers ready‑to‑use simulators and curricula across specialties such as robotic surgery, endovascular procedures, laparoscopy, endoscopy, ultrasound, and emergency medicine, and provides custom simulation solutions for medical‑technology companies.
image: https://surgicalscience.com/wp-content/uploads/2026/08/AdobeStock_657046818-scaled.jpeg
layout: provider
modified: '2026-12-22'
name: Surgical Science
nav: Providers
network: true
overview: Surgical Science is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Simulation, Healthcare Training, Surgical Education, Ultrasound Training, and Robotic Surgery Simulation.
random_paper: 19
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 8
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
    discoverability: 67.9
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
  name: Surgical Science Domain Security
  slug: surgscience-domain-security
  summary_line: TLSv1.3 · DMARC
slug: surgscience
tags:
- Medical Simulation
- Healthcare Training
- Surgical Education
- Ultrasound Training
- Robotic Surgery Simulation
- Endovascular Simulation
- Laparoscopy Simulation
- Industry Solutions
website: https://surgicalscience.com
---
