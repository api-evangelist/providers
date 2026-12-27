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
  href: https://artifacts.apis.io/jovian/plans/jovian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jovian-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jovian/llms/jovian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jovian-llms.txt
- group: agent
  href: https://artifacts.apis.io/jovian/well-known/jovian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jovian-well-known.yml
- group: other
  href: https://artifacts.apis.io/jovian/hosts/jovian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jovian-hosts.yml
- group: build
  href: https://artifacts.apis.io/jovian/packages/jovian-packages.yml
  title: ''
  type: SDKs
  url: packages/jovian-packages.yml
- group: build
  href: https://artifacts.apis.io/jovian/packages/jovian-packages.yml
  title: ''
  type: Packages
  url: packages/jovian-packages.yml
- group: auth
  href: https://artifacts.apis.io/jovian/security/jovian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jovian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jovian.com
- group: commercial
  title: ''
  type: Pricing
  url: https://jovian.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://jovian.com/login?next=%2F
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jovian.com/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jovian.com/privacy-policy.html
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@jovianhq
created: '2026-12-17'
description: Jovian is an online learning platform, operated by SwiftAce Inc. and backed by Y Combinator, that offers beginner-friendly, practical courses in data analysis with Python and Pandas, machine learning, deep learning with PyTorch, natural language processing, data structures and algorithms, SQL and business intelligence, and web development with HTML, CSS, Flask and Node.js. Learners build real-world projects and earn certificates to advance their careers. Jovian does not publish a public developer API or API documentation on its website.
image: https://jovian.com/icon-512.png
layout: provider
modified: '2026-12-17'
name: Jovian
nav: Providers
network: true
overview: 'Jovian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, E-Learning, Data Science, and Machine Learning.


  Jovian''s developer surface includes pricing, signup flow, YouTube channel, and 10 more developer resources.'
plans:
- name: Jovian Plans Pricing
  plan_count: 3
  slug: jovian-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 18.4
      score: 8.2
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jovian Domain Security
  slug: jovian-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jovian
tags:
- Company
- Education
- E-Learning
- Data Science
- Machine Learning
- Programming Courses
- Y Combinator
website: https://jovian.com
---
