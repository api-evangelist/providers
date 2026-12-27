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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/edurev/hosts/edurev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edurev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/edurev/security/edurev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edurev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edurev.in/
- group: company
  title: ''
  type: About
  url: https://edurev.in/aboutus
- group: operate
  title: ''
  type: Support
  url: https://edurev.in/faq
- group: operate
  title: ''
  type: Contact
  url: https://edurev.in/contactus
- group: commercial
  title: ''
  type: Pricing
  url: https://edurev.in/Payment/SubSearchPage
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@edurev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edurev.in/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edurev.in/privacypolicy
- group: company
  title: ''
  type: Careers
  url: https://edurev.in/careers
- group: company
  title: ''
  type: Twitter
  url: https://x.com/edurevapp
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@edurev8937
created: '2026-12-15'
description: EduRev ("Education Revolution", EduRev Inc) is an Indian online learning platform and mobile app, backed by Y Combinator, that helps students prepare for entrance, competitive and school exams with courses, video lectures, notes, mock tests and MCQ practice, plus performance analysis that shows a learner their strengths and weaknesses. Premium access is sold as the EduRev Infinity subscription. EduRev does not publish a public developer API or developer portal on its website.
image: https://cn.edurev.in/cdn_assets/v353/assets/logo/edurev_400.jpg
layout: provider
modified: '2026-12-15'
name: EduRev
nav: Providers
network: true
overview: 'EduRev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Exam Preparation.


  EduRev''s developer surface includes support, pricing, engineering blog, YouTube channel, and 9 more developer resources.'
plans:
- name: EduRev Plans Pricing
  plan_count: 0
  slug: edurev-plans-pricing
random_paper: 11
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 18.4
      score: 11.6
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EduRev Domain Security
  slug: edurev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edurev
tags:
- Company
- Education
- EdTech
- E-Learning
- Exam Preparation
- Online Courses
- Mobile App
- India
website: https://edurev.in/
---
