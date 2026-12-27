---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/lingt/plans/lingt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lingt-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lingt/hosts/lingt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lingt-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lingt/security/lingt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lingt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lingt.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lingt.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lingt.com/tutorial/
- group: operate
  title: ''
  type: Support
  url: https://www.lingt.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://www.lingt.com/signup/
- group: start
  title: ''
  type: Login
  url: https://www.lingt.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lingt.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lingt.com/privacy/
created: '2026-12-23'
description: Lingt (Lingt Language, Inc., San Francisco, CA; Y Combinator-backed) is a web application for language teachers to create speaking assignments and oral assessments for their students using a drag-and-drop editor with voice, video and images. Teachers manage student submissions, review recorded responses and give individualized feedback, with offerings for IB and AP language courses and free, Teacher and School/district plans. The public site publishes no developer API, API documentation or developer portal.
image: https://s3.amazonaws.com/lingt-media/lingt-share-img.png
layout: provider
modified: '2026-12-23'
name: Lingt
nav: Providers
network: true
overview: 'Lingt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Language Learning, and Assessment.


  Lingt''s developer surface includes pricing, getting-started guide, support, signup flow, and 7 more developer resources.'
plans:
- name: Lingt Plans Pricing
  plan_count: 3
  slug: lingt-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 20.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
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
  name: Lingt Domain Security
  slug: lingt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lingt
tags:
- Company
- Education
- EdTech
- Language Learning
- Assessment
- Speaking Practice
website: https://www.lingt.com/
---
