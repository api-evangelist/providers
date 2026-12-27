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
  href: https://artifacts.apis.io/medicalip/hosts/medicalip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medicalip-hosts.yml
- group: other
  href: https://artifacts.apis.io/medicalip/vendors/medicalip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medicalip-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medicalip.com/KR/MDBOX/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://medicalip.com/news/
- group: start
  title: ''
  type: Login
  url: https://medicalip.com/login/?callbackUrl=%2Findex%2F
- group: auth
  href: https://artifacts.apis.io/medicalip/security/medicalip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medicalip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medicalip.com
coverage:
  checked: '2026-12-16'
  detail: The provider's website loads content via JavaScript and no machine‑readable API documentation was found.
  evidence:
  - status: 200
    url: https://medicalip.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Medicalip (MEDICAL IP) develops AI-driven medical imaging analysis solutions, including digital twin technology, body composition analysis, and 3D anatomical education tools. Their products such as DeepCatch, DeepFore, and MEDIP Pro aim to empower clinicians and patients with precise health insights, supporting research, clinical care, and educational initiatives across Korea, the US, and other regions.
image: https://medicalip.com/images/logos/thumb.jpg
layout: provider
modified: '2026-12-15'
name: Medicalip
nav: Providers
network: true
overview: Medicalip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Imaging AI, Digital Twin, Body Composition Analysis, Clinical Research, and Healthcare AI.
random_paper: 16
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 12.1
      score: 4.1
      weight: 0.15
    base: 8.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Medicalip Domain Security
  slug: medicalip-domain-security
  summary_line: TLSv1.3 · HSTS
slug: medicalip
tags:
- Medical Imaging AI
- Digital Twin
- Body Composition Analysis
- Clinical Research
- Healthcare AI
website: https://medicalip.com
---
