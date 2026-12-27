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
- group: other
  href: https://artifacts.apis.io/planmember-financial/hosts/planmember-financial-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/planmember-financial-hosts.yml
- group: other
  href: https://artifacts.apis.io/planmember-financial/vendors/planmember-financial-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/planmember-financial-vendors.yml
- group: auth
  href: https://artifacts.apis.io/planmember-financial/security/planmember-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planmember-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.planmember.com/financial/
- group: company
  title: ''
  type: About
  url: https://www.planmember.com/financial/about-planmember/
- group: operate
  title: ''
  type: Support
  url: https://www.planmember.com/financial/contact-planmember/
- group: company
  title: ''
  type: Newsroom
  url: https://www.planmember.com/financial/press-releases/
- group: company
  title: ''
  type: Careers
  url: https://www.planmember.com/financial/careers/
- group: start
  title: ''
  type: Login
  url: https://www.planmember.com/Login.cfm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planmember.com/financial/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planmember.com/financial/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/planmember/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/PlanMemberSecurities/
coverage:
  checked: '2026-12-23'
  detail: PlanMember Financial's WordPress site (www.planmember.com/financial/, 52 pages in its page sitemap) links no developer, API or docs page, only a customer Login.cfm portal and a distribution-partners page, and api.planmember.com does not resolve.
  evidence:
  - status: 200
    url: https://www.planmember.com/financial/
  - status: 200
    url: https://www.planmember.com/financial/sitemap_index.xml
  - status: 200
    url: https://www.planmember.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: PlanMember Financial Corporation (PlanMember) is a US retirement planning and investment firm that has served members nationwide for more than three decades. Its membership model serves individuals, employers and financial professionals, combining employer retirement plan services, individual financial planning and wealth management, and financial and lifestyle education. No public developer API, documentation or developer portal was found on its website (www.planmember.com/financial/).
image: https://www.planmember.com/financial/wp-content/uploads/sites/10/2025/04/PMColorlogoflat-2022.svg
layout: provider
modified: '2026-12-23'
name: PlanMember Financial
nav: Providers
network: true
overview: 'PlanMember Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Retirement Planning, Wealth Management, and Investment.


  PlanMember Financial''s developer surface includes support and 12 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlanMember Financial Domain Security
  slug: planmember-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: planmember-financial
tags:
- Company
- Financial Services
- Retirement Planning
- Wealth Management
- Investment
- Retirement Plans
- Financial Education
website: https://www.planmember.com/financial/
---
