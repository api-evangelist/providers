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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/reup-education/well-known/reup-education-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reup-education-well-known.yml
- group: other
  href: https://artifacts.apis.io/reup-education/hosts/reup-education-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reup-education-hosts.yml
- group: other
  href: https://artifacts.apis.io/reup-education/vendors/reup-education-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reup-education-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reupeducation.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reupeducation.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://reupeducation.com/category/press/
- group: auth
  href: https://artifacts.apis.io/reup-education/security/reup-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reup-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reupeducation.com/
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found at the provider's API host https://api.reupeducation.com/.
  evidence:
  - status: 0
    url: https://api.reupeducation.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: ReUp Education provides an all‑in‑one solution to re‑engage adult learners who have stopped out of college, helping states, institutions and learners to re‑enroll, complete degrees, and boost economic outcomes. Their platform offers outreach, data analytics, coaching, and technology tools to close equity gaps and improve retention and graduation rates across the United States.
image: https://reupeducation.com/wp-content/uploads/2026/10/cropped-Re-Up-transparent.webp
layout: provider
modified: '2026-12-20'
name: ReUp Education
nav: Providers
network: true
overview: ReUp Education is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Re-Engagement, Adult Learners, Workforce Development, and Data Analytics.
random_paper: 5
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 18.4
      score: 16.3
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.09
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReUp Education Domain Security
  slug: reup-education-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reup-education
tags:
- Education
- Re-Engagement
- Adult Learners
- Workforce Development
- Data Analytics
website: https://reupeducation.com/
---
