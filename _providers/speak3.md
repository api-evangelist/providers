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
  href: https://artifacts.apis.io/speak3/hosts/speak3-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/speak3-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://speak3.com/terms_of_use.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://speak3.com/privacy_policy.php
- group: auth
  href: https://artifacts.apis.io/speak3/security/speak3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speak3-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speak3.com
coverage:
  checked: '2026-12-22'
  detail: The provider’s website offers no machine‑readable API specification despite having a public site.
  evidence:
  - status: 200
    url: https://speak3.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Speak3 provides English language courses in Hong Kong, offering programmes for primary, secondary and professional learners. The company operates both physical classrooms and online resources, focusing on innovative teaching methods and personalized learning experiences. Their services include courses for schools, individual students, and corporate training, with a range of levels from beginner to advanced proficiency.
layout: provider
modified: '2026-12-22'
name: Speak3
nav: Providers
network: true
overview: Speak3 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Language Learning, Hong Kong, and Courses.
random_paper: 23
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Speak3 Domain Security
  slug: speak3-domain-security
  summary_line: TLSv1.3 · DMARC
slug: speak3
tags:
- Company
- Education
- Language Learning
- Hong Kong
- Courses
website: https://speak3.com
---
