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
api_count: 1
apis:
- description: Neurolens provides therapeutic lenses; API documentation not publicly available.
  name: Neurolens API
  slug: neurolens-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/neurolens/hosts/neurolens-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neurolens-hosts.yml
- group: auth
  href: https://artifacts.apis.io/neurolens/security/neurolens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurolens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neurolens.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neurolens.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neurolens.com/terms-of-service/
coverage:
  checked: '2026-12-16'
  detail: Neurolens sells therapeutic lenses and provides no public API documentation.
  evidence:
  - status: 404
    url: https://api.neurolens.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Neurolens provides therapeutic lenses that alleviate symptoms of eye misalignment such as headaches, motion sickness, neck pain, eye strain, and light sensitivity. The company offers a non‑invasive, prescription‑customized solution backed by clinical studies, aiming to improve patients’ quality of life without side effects.
image: https://neurolens.com/wp-content/uploads/2025/07/Vector-2.png
layout: provider
modified: '2026-12-16'
name: Neurolens
nav: Providers
network: true
overview: Neurolens is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Therapeutic Lenses, Vision Care, Headache Relief, Motion Sickness, and Neck Pain.
random_paper: 27
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.1
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neurolens Domain Security
  slug: neurolens-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neurolens
tags:
- Therapeutic Lenses
- Vision Care
- Headache Relief
- Motion Sickness
- Neck Pain
website: https://neurolens.com/
---
