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
    agent_skills: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/paravision/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/paravision/llms/paravision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paravision-llms.txt
- group: agent
  href: https://artifacts.apis.io/paravision/well-known/paravision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paravision-well-known.yml
- group: other
  href: https://artifacts.apis.io/paravision/hosts/paravision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paravision-hosts.yml
- group: other
  href: https://artifacts.apis.io/paravision/vendors/paravision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paravision-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.paravision.ai/trust/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paravision.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.paravision.ai/newsroom/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paravision.ai/
- group: auth
  href: https://artifacts.apis.io/paravision/security/paravision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paravision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paravision.ai/
coverage:
  checked: '2026-12-18'
  detail: Documentation is public but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found despite probing known hosts.
  evidence:
  - status: error
    url: https://api.paravision.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Paravision provides AI-powered identity verification tools, including face recognition, liveness detection, deepfake detection, and age estimation. Its solutions are used by government programs, travel and border authorities, payments providers, event venues, and physical security applications for biometric authentication and fraud prevention.
layout: provider
modified: '2026-12-18'
name: Paravision
nav: Providers
network: true
overview: 'Paravision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Face Recognition, Liveness Detection, Deepfake Detection, Identity Verification, and Biometric Authentication.


  Paravision''s developer surface includes documentation and 10 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    base: 11.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Paravision Domain Security
  slug: paravision-domain-security
  summary_line: TLSv1.3 · DMARC
slug: paravision
tags:
- Face Recognition
- Liveness Detection
- Deepfake Detection
- Identity Verification
- Biometric Authentication
- Digital Identity
- Payments
- Physical Security
website: https://www.paravision.ai/
---
