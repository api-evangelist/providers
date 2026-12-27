---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mentalhappy/plans/mentalhappy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mentalhappy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mentalhappy/conformance/mentalhappy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mentalhappy-conformance.yml
- group: other
  href: https://artifacts.apis.io/mentalhappy/hosts/mentalhappy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mentalhappy-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentalhappy/vendors/mentalhappy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mentalhappy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mentalhappy.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mentalhappy.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mentalhappy.com/know-how/pricing-groups
- group: company
  title: ''
  type: Blog
  url: https://www.mentalhappy.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mentalhappy.com/know-how/group-leader/getting-started/create-a-support-group
- group: auth
  href: https://artifacts.apis.io/mentalhappy/security/mentalhappy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentalhappy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.MentalHappy.com
coverage:
  checked: '2026-12-22'
  detail: MentalHappy offers a web platform for support groups but provides no public developer documentation or machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.mentalhappy.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: MentalHappy provides an online platform that connects individuals seeking mental health support with expert‑led, evidence‑based support groups. Users can browse, join, or start virtual groups focused on a wide range of topics, from anxiety and depression to stress management and mindfulness. The service emphasizes privacy, community moderation, and professional facilitation to ensure safe, constructive environments for participants. By leveraging video conferencing and integrated scheduling, MentalHappy aims to make peer support accessible anytime, anywhere, fostering lasting wellbeing and shared experiences among its members.
image: https://cdn.prod.website-files.com/5eb1d5b6f623cb64d7b7735f/6638fa5813261803b76c5b9c_social%20share%20img%20(1).png
layout: provider
modified: '2026-12-21'
name: MentalHappy
nav: Providers
network: true
overview: 'MentalHappy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Online Support, Community, and Platform.


  MentalHappy''s developer surface includes pricing, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: MentalHappy Plans Pricing
  plan_count: 9
  slug: mentalhappy-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 20.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MentalHappy Domain Security
  slug: mentalhappy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mentalhappy
tags:
- Company
- Mental Health
- Online Support
- Community
- Platform
website: http://www.MentalHappy.com
---
