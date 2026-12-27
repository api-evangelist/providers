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
- group: agent
  href: https://artifacts.apis.io/genm/llms/genm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genm-llms.txt
- group: auth
  href: https://artifacts.apis.io/genm/well-known/genm-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/genm-help-security.txt
- group: agent
  href: https://artifacts.apis.io/genm/well-known/genm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genm-well-known.yml
- group: other
  href: https://artifacts.apis.io/genm/hosts/genm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/genm-hosts.yml
- group: other
  href: https://artifacts.apis.io/genm/vendors/genm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/genm-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.acadium.com/en/articles/6194490-onboarding-your-apprentice
- group: docs
  title: ''
  type: Documentation
  url: https://help.acadium.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Acadium
- group: company
  title: ''
  type: Website
  url: https://acadium.com
- group: start
  title: ''
  type: SignUp
  url: https://app.acadium.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.acadium.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acadium.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acadium.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acadium.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://help.acadium.com
- group: company
  title: ''
  type: Blog
  url: https://www.acadium.com/blog
- group: auth
  href: https://artifacts.apis.io/genm/security/genm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genm-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/genm/terms/genm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genm/privacy/genm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genm/eligibility/genm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/genm/ai-preferences/genm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/genm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/genm/data-license/genm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/genm-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: 'Identity guard (roadmap#1203): the record names GenM, but the body the pass wrote describes a different business -- the recorded name ''GenM'' was replaced with ''Acadium'', which shares nothing with it'
  evidence:
  - status: null
    url: https://acadium.com
  reason: domain-reassigned
  state: none
created: '2026-07-17'
description: GenM (now operating as Acadium) is a digital marketing career and apprenticeship platform that connects emerging marketers with mentors and businesses. The platform offers free digital marketing courses (SEO, social media, email, and content marketing), hands-on MicroTasks for portfolio building, three-month remote apprenticeships, and Acadium Plus, an eight-week program that leads to full-time hiring. Businesses use Acadium to crowdsource marketing work and mentor emerging talent while growing their operations. GenM was surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment; the company operates a consumer/business web application at app.acadium.com and publishes no public developer API surface.
image: https://www.acadium.com/wp-content/uploads/2022/08/cropped-Square-Logo-270x270.png
layout: provider
modified: '2026-07-19'
name: GenM
nav: Providers
network: true
overview: 'GenM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Marketing, Education, Apprenticeships, and Marketing Talent.


  GenM''s developer surface includes getting-started guide, documentation, signup flow, pricing, support, engineering blog, and 16 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 18.4
      score: 10.4
      weight: 0.15
    base: 20.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.3
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genm/genm-2026-07-25T215621.png
security:
- kind: domain-security
  name: GenM Domain Security
  slug: genm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genm
tags:
- Company
- Digital Marketing
- Education
- Apprenticeships
- Marketing Talent
- Online Courses
- Career Platform
- Mentorship
website: https://acadium.com
---
