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
  href: https://artifacts.apis.io/female-invest/plans/female-invest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/female-invest-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/female-invest/well-known/female-invest-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/female-invest-support-security.txt
- group: agent
  href: https://artifacts.apis.io/female-invest/well-known/female-invest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/female-invest-well-known.yml
- group: other
  href: https://artifacts.apis.io/female-invest/hosts/female-invest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/female-invest-hosts.yml
- group: other
  href: https://artifacts.apis.io/female-invest/vendors/female-invest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/female-invest-vendors.yml
- group: auth
  href: https://artifacts.apis.io/female-invest/security/female-invest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/female-invest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.femaleinvest.com/
- group: start
  title: ''
  type: SignUp
  url: https://checkout.femaleinvest.com/
- group: start
  title: ''
  type: Login
  url: https://app.femaleinvest.com/
- group: operate
  title: ''
  type: Support
  url: https://support.femaleinvest.com/en/
- group: operate
  title: ''
  type: FAQ
  url: https://www.femaleinvest.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.femaleinvest.com/magazine
- group: company
  title: ''
  type: Newsroom
  url: https://www.femaleinvest.com/magazine-categories/news
- group: company
  title: ''
  type: PressKit
  url: https://www.femaleinvest.com/resources/press-kit
- group: company
  title: ''
  type: About
  url: https://www.femaleinvest.com/mission
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/femaleinvest
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.femaleinvest.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.femaleinvest.com/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/femaleinvest
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/female-invest/
coverage:
  checked: '2026-12-16'
  detail: Female Invest is a consumer financial-education app (www.femaleinvest.com, CVR 40372555) whose site links no developer docs, API reference or llms.txt; /developers and /api return 404, api.femaleinvest.com does not resolve, and its only GitHub repo (FemaleInvest/tech-interviews) holds no contract.
  evidence:
  - status: 200
    url: https://www.femaleinvest.com/
  - status: 404
    url: https://www.femaleinvest.com/developers
  - status: 404
    url: https://www.femaleinvest.com/api
  - status: 404
    url: https://www.femaleinvest.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/femaleinvest/repos
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Female Invest is a financial education platform and mobile money app built specifically for women, aimed at closing the financial gender gap in investing. Members set a personal goal such as investing, budgeting or growing savings and follow short learning paths, courses, a trading simulator, budgeting tools and worksheets, plus a member community and live events, available on the web and in iOS and Android apps. The company is registered in Denmark (CVR 40372555), serves members internationally, and is backed by Y Combinator. It does not publish a public developer API.
image: https://cdn.prod.website-files.com/637d063c1e970c59971b1066/68c9664155f62655ac0e614b_Open%20Graph%20Image%20-%20Generic.webp
layout: provider
modified: '2026-12-16'
name: Female Invest
nav: Providers
network: true
overview: 'Female Invest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Education, Investing, Personal Finance, and Fintech.


  Female Invest''s developer surface includes signup flow, support, FAQ, engineering blog, and 16 more developer resources.'
plans:
- name: Female Invest Plans Pricing
  plan_count: 1
  slug: female-invest-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 18.4
      score: 17.1
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.1
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Female Invest Domain Security
  slug: female-invest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: female-invest
tags:
- Company
- Financial Education
- Investing
- Personal Finance
- Fintech
- Women
- Mobile App
website: https://www.femaleinvest.com/
---
