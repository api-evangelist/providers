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
  type: Website
  url: https://www.stepful.com/
- group: company
  title: ''
  type: Blog
  url: https://www.stepful.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.stepful.com/faq
- group: start
  title: ''
  type: Login
  url: https://classroom.stepful.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stepful.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stepful.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stepful
- group: auth
  title: ''
  type: Compliance
  url: https://www.stepful.com/regulatory-information
- group: design
  href: https://artifacts.apis.io/stepful/conformance/stepful-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stepful-conformance.yml
- group: build
  href: https://artifacts.apis.io/stepful/packages/stepful-packages.yml
  title: ''
  type: Packages
  url: packages/stepful-packages.yml
- group: auth
  href: https://artifacts.apis.io/stepful/security/stepful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stepful-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/stepful/llms/stepful-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stepful-llms.txt
- group: commercial
  href: https://artifacts.apis.io/stepful/plans/stepful-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stepful-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stepful/rate-limits/stepful-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stepful-rate-limits.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/stepful_stock/
- group: commercial
  href: https://artifacts.apis.io/stepful/terms/stepful-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stepful-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stepful/privacy/stepful-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stepful-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stepful/eligibility/stepful-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stepful-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stepful/ai-preferences/stepful-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stepful-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stepful/data-license/stepful-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stepful-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Stepful ships an AI-assisted healthcare-training platform only as an end-user product — its student classroom and staff admin apps are Rails/Devise logins with no API, and full contract discovery across six stepful.com hosts found no OpenAPI, GraphQL, MCP, agent card or webhook surface; the only APIs answering on a stepful.com hostname are vendor CNAMEs (c.stepful.com is Converge, issuer app.runconverge.com; k.stepful.com is a PostHog proxy) and are not Stepful's.
  evidence:
  - status: 404
    url: https://www.stepful.com/openapi.json
  - status: 404
    url: https://www.stepful.com/.well-known/agent-card.json
  - status: 404
    url: https://classroom.stepful.com/api/v1/openapi.json
  - status: 404
    url: https://admin.stepful.com/api-docs
  - status: 200
    url: https://c.stepful.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: 'Stepful is a New York-based healthcare workforce education company that trains people with a high-school education for entry-level allied-health roles in as little as four months. It runs live, cohort-based online programs — Medical Assistant, Pharmacy Technician, Patient Care Technician, Medical Administrative Assistant, Surgical Technologist, Dental Assistant, Phlebotomy Technician, Sterile Processing and Practical Nursing — pairing virtual instructor-led classes and 1:1 coaching with at-home clinical skills kits, employer-site clinical rotations and an AI-assisted practice platform, then places graduates into hospital and clinic jobs. Its "School-as-a-Service" employer product lets health systems stand up in-house training and upskilling pipelines. Stepful is backed by Y Combinator, Oak HC/FT and Reach Capital, has raised a $31.5M Series B and a $55M Series C, and reports having served more than 30,000 students. It is a Delaware corporation approved to operate by state career-school
  boards in Alabama, California, Indiana, Kentucky, Michigan, Ohio, Pennsylvania, Texas and Utah. Stepful publishes no public developer API: its student classroom and staff admin applications are both authenticated-only, and no OpenAPI, GraphQL, MCP or webhook contract is served from any host it controls.'
image: https://cdn.prod.website-files.com/60fae2951956f7e83dd6018b/6894edaeb10999d0cfd0257e_logo.svg
layout: provider
modified: '2026-08-29'
name: Stepful
nav: Providers
network: true
overview: 'Stepful is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Healthcare, Workforce Development, and E-Learning.


  Stepful''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Stepful Plans Pricing
  plan_count: 0
  slug: stepful-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Stepful Rate Limits
  slug: stepful-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 18.4
      score: 17.8
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.25
  coverage:
    artifact_dirs: 16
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stepful/stepful-2026-09-02T160844.png
security:
- kind: domain-security
  name: Stepful Domain Security
  slug: stepful-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stepful
tags:
- Company
- Education
- Healthcare
- Workforce Development
- E-Learning
- Certification
- Allied Health
- Career Training
- Staffing
- EdTech
website: https://www.stepful.com/
---
