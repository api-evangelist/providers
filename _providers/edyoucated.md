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
  href: https://artifacts.apis.io/edyoucated/plans/edyoucated-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edyoucated-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/edyoucated/security/edyoucated-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edyoucated-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edyoucated.org
- group: company
  title: ''
  type: Blog
  url: https://edyoucated.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://edyoucated.org/preise
- group: start
  title: ''
  type: SignUp
  url: https://edyoucated.org/kostenlos-testen
- group: start
  title: ''
  type: Login
  url: https://app.edyoucated.org/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edyoucated.org/rechtliches/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edyoucated.org/rechtliches/datenschutz
- group: commercial
  href: https://artifacts.apis.io/edyoucated/terms/edyoucated-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edyoucated-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edyoucated/privacy/edyoucated-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edyoucated-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edyoucated/eligibility/edyoucated-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edyoucated-eligibility.yml
created: '2026-07-17'
description: Edyoucated is a German SaaS company offering an AI-powered corporate learning and skills-management platform for mid-to-large enterprises. The product combines a learning management / learning experience system (central management of training, mandatory compliance training, seminar administration, AI-assisted content creation, blended learning, and learning analytics) with skills management (skill cataloging, assessments, gap analysis, expert identification, and career guidance) to give organizations a common language for skills and personalized learning pathways. It also offers consulting for custom skill-taxonomy development. Customers include Deutsche Bahn, BASF, Shopware, and Finanz Informatik. Edyoucated is a portfolio company of Earlybird Venture Capital. As of this profile the company publishes no public developer/API surface, developer portal, OpenAPI, or documentation.
image: https://cdn.prod.website-files.com/5d4c101671ecaf6f6eb30973/6212d3e2dd5786d93aad5fa0_edyoucated_logo--default--color--no_spacing.svg
layout: provider
modified: '2026-07-19'
name: Edyoucated
nav: Providers
network: true
overview: 'Edyoucated is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Learning, and LMS.


  Edyoucated''s developer surface includes engineering blog, pricing, signup flow, and 9 more developer resources.'
plans:
- name: Edyoucated Plans Pricing
  plan_count: 2
  slug: edyoucated-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 18.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.63
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edyoucated/edyoucated-2026-07-25T212919.png
security:
- kind: domain-security
  name: Edyoucated Domain Security
  slug: edyoucated-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edyoucated
tags:
- Company
- Education
- EdTech
- Learning
- LMS
- Skills Management
- Corporate Training
- Talent Development
- Software-as-a-Service
- Artificial Intelligence
website: https://edyoucated.org
---
