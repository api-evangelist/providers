---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- group: company
  title: ''
  type: Blog
  url: https://www.vipkid.com/blog/
- group: auth
  href: https://artifacts.apis.io/vipkid/security/vipkid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vipkid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vipkid.com/
- group: company
  title: ''
  type: About
  url: https://www.vipkid.com/mkt/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.vipkid.com/mkt/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.vipkid.com/mkt/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.vipkid.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vipkid.com/landing/teach-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vipkid.com/landing/teach-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VIPKID-OpenSource
- group: build
  href: https://artifacts.apis.io/vipkid/packages/vipkid-packages.yml
  title: ''
  type: Packages
  url: packages/vipkid-packages.yml
- group: design
  href: https://artifacts.apis.io/vipkid/conformance/vipkid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vipkid-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vipkid/conformance/vipkid-conformance.yml
  title: ''
  type: Compliance
  url: conformance/vipkid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vipkid/llms/vipkid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vipkid-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vipkid/plans/vipkid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vipkid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vipkid/rate-limits/vipkid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vipkid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vipkid/terms/vipkid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vipkid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vipkid/privacy/vipkid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vipkid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vipkid/eligibility/vipkid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vipkid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vipkid/ai-preferences/vipkid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vipkid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vipkid/data-license/vipkid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vipkid-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: VIPKid ships only consumer apps and a teacher portal — there is no developer subdomain at all (developer/docs/developers/openapi .vipkid.com and .vipkid.com.cn all fail to resolve), /openapi.json and /swagger.json return 404 or 502 on all nine VIPKid and VIPTeacher hosts, and every /.well-known/* request on the main domains is 302'd to Akamai's domain-control-validation host rather than answered with a document.
  evidence:
  - status: 404
    url: https://api.vipkid.com/openapi.json
  - status: 502
    url: https://www.vipkid.com/openapi.json
  - status: 302
    url: https://www.vipkid.com/.well-known/security.txt
  - status: 404
    url: https://www.vipteacher.com/.well-known/agent-card.json
  - status: 404
    url: https://open.vipkid.com.cn/swagger.json
  - status: 500
    url: https://blog.vipkid.com/
  reason: no-developer-program
  state: none
created: '2026-09-04'
description: VIPKid (Beijing Dami Technology Co., Ltd. / 北京大米科技有限公司) is an online language-education company founded in 2013 that connects children with English teachers over one-to-one live video lessons, and runs a global teacher-marketplace side (VIPTeacher) alongside consumer learning brands including Lingo Bus, VIPKID AI 双师智学, VIPKID 国际教育 and the Dino parent-child reading rooms. The product is delivered entirely as consumer web and mobile apps and a teacher portal; VIPKid publishes no public developer program, API reference, or machine-readable contract of any kind.
image: https://img.vipkidstatic.com/teacher/FBShare_Image_1200x630.png
layout: provider
modified: '2026-10-06'
name: VIPKid
nav: Providers
network: true
overview: 'VIPKid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Language Learning.


  VIPKid''s developer surface includes engineering blog, support, signup flow, and 18 more developer resources.'
plans:
- name: VIPKid Plans Pricing
  plan_count: 0
  slug: vipkid-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: VIPKid Rate Limits
  slug: vipkid-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 18.4
      score: 18.9
      weight: 0.15
    base: 16.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 16.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vipkid/vipkid-2026-10-11T133013.png
security:
- kind: domain-security
  name: VIPKid Domain Security
  slug: vipkid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vipkid
tags:
- Company
- Education
- EdTech
- E-Learning
- Language Learning
- English Language Teaching
- Tutoring
- K-12
- Consumer
- China
website: https://www.vipkid.com/
---
