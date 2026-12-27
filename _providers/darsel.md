---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/darsel/plans/darsel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/darsel-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/darsel/hosts/darsel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/darsel-hosts.yml
- group: other
  href: https://artifacts.apis.io/darsel/vendors/darsel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/darsel-vendors.yml
- group: auth
  href: https://artifacts.apis.io/darsel/security/darsel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/darsel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.darsel.tech/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.darsel.tech/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.darsel.tech/privacy-policy
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/DarselTech
created: '2026-12-15'
description: Darsel is an education technology nonprofit, emerging from research at Harvard and Stanford, that runs a text-based personalized learning platform for K12 students and teachers in low-resource, low-connectivity environments. Students learn curriculum-aligned math through simple low-bandwidth channels such as SMS, WhatsApp and Facebook Messenger with no app to download, while partner schools and math teachers receive data on their students' progress. Darsel is backed by Y Combinator. No public developer API, documentation or developer portal was found on its website.
image: https://static1.squarespace.com/static/5eb716bf1e54267d65b89b93/t/615df33ae90f074eb8800de2/1633547066689/Darsel+Logo+-+Main+on+White+%28no+circle%29.png?format=1500w
layout: provider
modified: '2026-12-15'
name: Darsel
nav: Providers
network: true
overview: Darsel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Non-Profit, and K-12.
plans:
- name: Darsel Plans Pricing
  plan_count: 1
  slug: darsel-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Darsel Rate Limits
  slug: darsel-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.78
      facet: regulatory
      mean: 18.4
      score: 6.5
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Darsel Domain Security
  slug: darsel-domain-security
  summary_line: TLSv1.3 · HSTS
slug: darsel
tags:
- Company
- Education
- EdTech
- Non-Profit
- K-12
- Personalized Learning
- SMS
- WhatsApp
website: https://www.darsel.tech/
---
