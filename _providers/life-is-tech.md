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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://life-is-tech.com/news/feed
- group: auth
  href: https://artifacts.apis.io/life-is-tech/security/life-is-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/life-is-tech-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/life-is-tech/llms/life-is-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/life-is-tech-llms.txt
- group: company
  title: ''
  type: Website
  url: https://life-is-tech.com/
- group: company
  title: ''
  type: About
  url: https://life-is-tech.com/about/
- group: other
  title: ''
  type: CompanyProfile
  url: https://life-is-tech.com/profile/
- group: other
  title: ''
  type: Products
  url: https://life-is-tech.com/product/
- group: company
  title: ''
  type: Blog
  url: https://note.com/lifeistech
- group: company
  title: ''
  type: News
  url: https://life-is-tech.com/news/
- group: operate
  title: ''
  type: PressRelease
  url: https://life-is-tech.com/news/pressrelease
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lifeistech
- group: operate
  title: ''
  type: Support
  url: https://form.run/@lifeistech-form
- group: start
  title: ''
  type: Login
  url: https://members.life-is-tech.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://life-is-tech.com/privacy-policy/
- group: commercial
  title: Terms of Service (Manabi DX)
  type: TermsOfService
  url: https://life-is-tech.com/terms-manabidx/
- group: company
  title: ''
  type: Careers
  url: https://jobs.life-is-tech.com/
- group: commercial
  href: https://artifacts.apis.io/life-is-tech/terms/life-is-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/life-is-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/life-is-tech/privacy/life-is-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/life-is-tech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/life-is-tech/eligibility/life-is-tech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/life-is-tech-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/life-is-tech/data-license/life-is-tech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/life-is-tech-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: 'Life is Tech sells finished digital-education products (camps, the Lesson school curriculum, corporate DX training) and runs no developer program at all: every /openapi.json, /graphql, /llms.txt and /.well-known/* path on all ten public hosts missed, its 16-repo GitHub org holds only Swift/Kotlin curriculum samples, and school sign-in is Microsoft/Google SSO issued by the school rather than a public OAuth app.'
  evidence:
  - status: 404
    url: https://life-is-tech.com/openapi.json
  - status: 403
    url: https://life-is-tech.com/.well-known/api-catalog
  - status: 403
    url: https://lifeistech-lesson.jp/openapi.json
  - status: 200
    url: https://dx.life-is-tech.com/zzz-control-9999
  - status: 200
    url: https://api.github.com/orgs/lifeistech
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: Life is Tech, Inc. (ライフイズテック株式会社) is a Tokyo-based education technology company founded on 6 July 2010 by Yusuke Mizuno, delivering digital, programming and AI education to Japanese teenagers, schools, municipalities and employers. Its products are "Life is Tech !" IT camps and year-round schools for junior and senior high school students, "Life is Tech ! Lesson" — a cloud-based information and programming curriculum used by roughly 4,000 public and private schools across some 600 municipalities — "Life is Tech ! Leaders" for university students, "Life is Tech ! Career" digital job-hunting support, and DX Readiness corporate digital-skills training. The company is a certified B Corporation (October 2022, the first Japanese EdTech to certify) and holds the PrivacyMark. Life is Tech sells finished learning products to schools and consumers; it publishes no public developer program, API, SDK or machine-readable contract.
image: https://life-is-tech.com/assets/meta/ogp.png
layout: provider
modified: '2026-10-06'
name: Life is Tech
nav: Providers
network: true
overview: 'Life is Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Learning, and Training.


  Life is Tech''s developer surface includes engineering blog, product news, support, and 17 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/life-is-tech/life-is-tech-2026-09-02T150251.png
security:
- kind: domain-security
  name: Life is Tech Domain Security
  slug: life-is-tech-domain-security
  summary_line: TLSv1.3
slug: life-is-tech
tags:
- Company
- Education
- EdTech
- Learning
- Training
- Programming Education
- Digital Skills
- Japan
website: https://life-is-tech.com/
---
