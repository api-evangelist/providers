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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/brainster/hosts/brainster-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brainster-hosts.yml
- group: other
  href: https://artifacts.apis.io/brainster/vendors/brainster-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brainster-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brainster.co/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://blog.brainster.co/
- group: auth
  href: https://artifacts.apis.io/brainster/security/brainster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai.brainster.co
coverage:
  checked: '2026-10-03'
  detail: The Brainster website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://brainster.co
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: Brainster is an AI-focused EdTech company based in Macedonia, offering online academies and professional training programs in artificial intelligence, technology, and marketing. Over the past 12 months, more than 7,000 participants from Macedonia, Slovenia, and Croatia have completed practical AI courses, gaining hands‑on experience in AI project implementation and deployment. The platform provides a range of courses for professionals, implementors, and marketers, aiming to equip learners with AI literacy and practical skills for the modern workforce.
image: https://ai.brainster.co/images/og-image.png
layout: provider
modified: '2026-10-03'
name: Brainster
nav: Providers
network: true
overview: 'Brainster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EdTech, Artificial Intelligence, Online Education, Macedonia, and Training.


  Brainster''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.44
      facet: regulatory
      mean: 18.4
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brainster/brainster-2026-11-03T122445.png
security:
- kind: domain-security
  name: Brainster Domain Security
  slug: brainster-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brainster
tags:
- EdTech
- Artificial Intelligence
- Online Education
- Macedonia
- Training
website: https://ai.brainster.co
---
