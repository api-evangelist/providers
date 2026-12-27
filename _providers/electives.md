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
  href: https://artifacts.apis.io/electives/hosts/electives-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electives-hosts.yml
- group: other
  href: https://artifacts.apis.io/electives/vendors/electives-vendors.yml
  title: ''
  type: Vendors
  url: vendors/electives-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.worktheworld.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.worktheworld.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.worktheworld.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.worktheworld.com/blog
- group: auth
  href: https://artifacts.apis.io/electives/security/electives-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electives-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.worktheworld.com/
coverage:
  checked: '2026-12-01'
  detail: The provider's website offers travel services and has no public API documentation or contracts.
  evidence:
  - status: 200
    url: https://www.worktheworld.com/
  reason: not-a-software-company
  state: none
created: '2026-11-30'
description: Electives provides a platform that connects students and healthcare professionals with voluntary internship opportunities abroad. Through partnerships with hospitals worldwide, the service offers placements in medical, nursing, midwifery, physical therapy, biomedical science, paramedicine, radiology, pharmacy, occupational therapy, and dental fields across destinations such as Vietnam, Sri Lanka, the Philippines, Tanzania, Nepal, and Ghana. Users can browse programs, apply online, and receive in‑country support, accommodation assistance, and safety resources, enabling them to gain practical experience while contributing to global health initiatives.
layout: provider
modified: '2026-11-30'
name: Work the World
nav: Providers
network: true
overview: 'Work the World is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Healthcare, Internships, Travel, and Platform.


  Work the World''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Work the World Domain Security
  slug: electives-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: electives
tags:
- Education
- Healthcare
- Internships
- Travel
- Platform
website: https://www.worktheworld.com/
---
