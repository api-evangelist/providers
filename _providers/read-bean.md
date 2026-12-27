---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/read-bean/plans/read-bean-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/read-bean-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/read-bean/hosts/read-bean-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/read-bean-hosts.yml
- group: auth
  href: https://artifacts.apis.io/read-bean/security/read-bean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/read-bean-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://readbean.app/
- group: company
  title: ''
  type: Blog
  url: https://readbean.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://readbean.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://readbean.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://readbean.app/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://readbean.app/account-deletion
coverage:
  checked: '2026-12-23'
  detail: Read Bean (Refond, Inc) is a consumer iOS/Android Chinese reading app whose Framer site (home, FAQ, pricing, blog, legal) mentions no API or developer program, and app.readbean.app serves only an unmodified create-next-app template.
  evidence:
  - status: 200
    url: https://readbean.app/
  - status: 200
    url: https://readbean.app/faq
  - status: 200
    url: https://app.readbean.app/
  - status: 404
    url: https://readbean.app/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Read Bean is a graded Chinese reading app from Refond, Inc (Y Combinator-backed) that turns real content into level-appropriate readings for Mandarin learners, with instant word lookup, saved vocabulary, spaced-repetition flashcard review, an AI chatbot and AI voice speaking practice. It ships as a consumer iOS and Android app sold on a subscription; it publishes no developer API.
image: https://framerusercontent.com/images/VuLwNTSnmWD9dqJmmzHHjkkP3Tk.png
layout: provider
modified: '2026-12-23'
name: Read Bean
nav: Providers
network: true
overview: 'Read Bean is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Language Learning, Education, Chinese, and Mobile App.


  Read Bean''s developer surface includes engineering blog, pricing, and 7 more developer resources.'
plans:
- name: Read Bean Plans Pricing
  plan_count: 3
  slug: read-bean-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Read Bean Domain Security
  slug: read-bean-domain-security
  summary_line: TLSv1.3 · HSTS
slug: read-bean
tags:
- Company
- Language Learning
- Education
- Chinese
- Mobile App
- Consumer
- Artificial Intelligence
website: https://readbean.app/
---
