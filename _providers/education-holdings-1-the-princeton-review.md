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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/education-holdings-1-the-princeton-review/security/education-holdings-1-the-princeton-review-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/education-holdings-1-the-princeton-review-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.princetonreview.com
- group: company
  title: ''
  type: About
  url: https://www.princetonreview.com/corporate/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.princetonreview.com/help/online-help
- group: operate
  title: ''
  type: Contact
  url: https://www.princetonreview.com/corporate/contact
- group: start
  title: ''
  type: Login
  url: https://www.princetonreview.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.princetonreview.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.princetonreview.com/privacy
- group: agent
  href: https://artifacts.apis.io/education-holdings-1-the-princeton-review/llms/education-holdings-1-the-princeton-review-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/education-holdings-1-the-princeton-review-llms.txt
- group: agent
  href: https://artifacts.apis.io/education-holdings-1-the-princeton-review/well-known/education-holdings-1-the-princeton-review-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/education-holdings-1-the-princeton-review-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/education-holdings-1-the-princeton-review/terms/education-holdings-1-the-princeton-review-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/education-holdings-1-the-princeton-review-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/education-holdings-1-the-princeton-review/privacy/education-holdings-1-the-princeton-review-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/education-holdings-1-the-princeton-review-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/education-holdings-1-the-princeton-review/eligibility/education-holdings-1-the-princeton-review-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/education-holdings-1-the-princeton-review-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/education-holdings-1-the-princeton-review/ai-preferences/education-holdings-1-the-princeton-review-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/education-holdings-1-the-princeton-review-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/education-holdings-1-the-princeton-review/data-license/education-holdings-1-the-princeton-review-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/education-holdings-1-the-princeton-review-data-license.yml
created: '2026-07-17'
description: Education Holdings 1 operates The Princeton Review, an educational services company offering standardized test preparation, one-on-one and on-demand tutoring, and college, graduate, medical, and law school admissions counseling. The Princeton Review prepares students for the SAT, ACT, PSAT, AP, MCAT, DAT, OAT, LSAT, GRE, GMAT, SSAT, ISEE, and SHSAT through live, self-paced, and honors courses, publishes college and graduate school rankings and guidebooks, and provides free practice tests, events, and study resources. The company was surfaced as a portfolio company of Bain Capital Ventures and profiled in the API Evangelist network. The Princeton Review operates a consumer web presence rather than a public developer program; it publishes an llms.txt AI-discovery file but does not expose a documented public API, developer portal, or OpenAPI at this time.
image: https://www.princetonreview.com/cms-content/tpr-logo-og.jpg
layout: provider
modified: '2026-07-19'
name: Education Holdings 1 (The Princeton Review)
nav: Providers
network: true
overview: 'Education Holdings 1 (The Princeton Review) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Education, Test Prep, and Tutoring.


  Education Holdings 1 (The Princeton Review)''s developer surface includes support and 14 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.85
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/education-holdings-1-the-princeton-review/education-holdings-1-the-princeton-review-2026-07-25T212905.png
security:
- kind: domain-security
  name: Education Holdings 1 (The Princeton Review) Domain Security
  slug: education-holdings-1-the-princeton-review-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: education-holdings-1-the-princeton-review
tags:
- Company
- Commerce
- Education
- Test Prep
- Tutoring
- Admissions
- EdTech
- Consumer
website: https://www.princetonreview.com
---
