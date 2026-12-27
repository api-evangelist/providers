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
  href: https://artifacts.apis.io/globish/plans/globish-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/globish-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/globish/hosts/globish-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globish-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.globish.co.th/courses/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/globish
- group: auth
  href: https://artifacts.apis.io/globish/security/globish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globish.co.th
- group: company
  title: ''
  type: Blog
  url: https://www.globish.co.th/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://app.globish.co.th/faq
- group: operate
  title: ''
  type: Support
  url: https://www.globish.co.th/contact-us
- group: company
  title: ''
  type: About
  url: https://www.globish.co.th/about
- group: start
  title: ''
  type: Login
  url: https://student.globish.co.th/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.globish.co.th/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.globish.co.th/privacy-policy
created: '2026-12-16'
description: Globish (Globish Academia) is a Thai online English-language school that teaches live, interactive English classes with foreign coaches, focused on speaking practice for working adults, kids and corporate teams, delivered through its own web and app learning platform. Its site describes it as the online English school with the most learners in Thailand. Backed by 500 Global; it does not publish a public developer API.
image: https://www.globish.co.th/front/img/landing-page/pic-globish-og.png
layout: provider
modified: '2026-12-16'
name: Globish
nav: Providers
network: true
overview: 'Globish is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Language Learning, and English.


  Globish''s developer surface includes getting-started guide, engineering blog, support, and 10 more developer resources.'
plans:
- name: Globish Plans Pricing
  plan_count: 3
  slug: globish-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Globish Rate Limits
  slug: globish-rate-limits
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 18.4
      score: 8.8
      weight: 0.15
    base: 19.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Globish Domain Security
  slug: globish-domain-security
  summary_line: TLSv1.2 · DMARC
slug: globish
tags:
- Company
- Education
- EdTech
- Language Learning
- English
- E-Learning
- Thailand
website: https://globish.co.th
---
