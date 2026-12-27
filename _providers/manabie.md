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
  href: https://artifacts.apis.io/manabie/hosts/manabie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manabie-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.manabie.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.manabie.com/ja/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.manabie.com/ja/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.manabie.com/ja/news
- group: auth
  href: https://artifacts.apis.io/manabie/security/manabie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manabie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.manabie.com
coverage:
  checked: '2026-12-15'
  detail: No machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) found on the provider's hosts.
  evidence:
  - status: 200
    url: https://www.manabie.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Manabie builds an all‑in‑one platform for education, offering an AI tutor, learning‑management system and school ERP. Founded in Singapore in 2019, it operates schools and partners in Japan, Vietnam and the Philippines, aiming to serve over 100 million learners by 2032. The company focuses on affordable, high‑quality digital education solutions powered by generative AI.
image: https://www.manabie.com/assets/og.png?v=42f9a2d5
layout: provider
modified: '2026-12-15'
name: Manabie
nav: Providers
network: true
overview: Manabie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Software-as-a-Service, Artificial Intelligence, EdTech, and Asia.
random_paper: 37
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.88
      facet: regulatory
      mean: 18.4
      score: 12.5
      weight: 0.15
    base: 9.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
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
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Manabie Domain Security
  slug: manabie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: manabie
tags:
- Education
- Software-as-a-Service
- Artificial Intelligence
- EdTech
- Asia
website: https://www.manabie.com
---
