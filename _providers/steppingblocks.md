---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- group: auth
  href: https://artifacts.apis.io/steppingblocks/well-known/steppingblocks-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steppingblocks-help-security.txt
- group: build
  href: https://artifacts.apis.io/steppingblocks/integrations/steppingblocks-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/steppingblocks-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/steppingblocks/plans/steppingblocks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/steppingblocks-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/steppingblocks/llms/steppingblocks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steppingblocks-llms.txt
- group: agent
  href: https://artifacts.apis.io/steppingblocks/well-known/steppingblocks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steppingblocks-well-known.yml
- group: other
  href: https://artifacts.apis.io/steppingblocks/hosts/steppingblocks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/steppingblocks-hosts.yml
- group: other
  href: https://artifacts.apis.io/steppingblocks/vendors/steppingblocks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/steppingblocks-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: http://help.steppingblocks.com/en/articles/18321394-onboarding-roadmap
- group: auth
  href: https://artifacts.apis.io/steppingblocks/security/steppingblocks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steppingblocks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.steppingblocks.com
- group: company
  title: ''
  type: Blog
  url: https://blog.steppingblocks.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.steppingblocks.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.steppingblocks.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.steppingblocks.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.steppingblocks.com/sign-up-for-your-school
- group: operate
  title: ''
  type: Support
  url: https://help.steppingblocks.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.steppingblocks.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/steppingblocks
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.steppingblocks.com/privacy-ccpa
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.steppingblocks.com/privacy-ccpa
coverage:
  checked: '2026-12-23'
  detail: Steppingblocks sells licensed SaaS dashboards to universities (SAML SSO, catalog spreadsheets, Handshake RSS import per its help center); its help-center llms.txt indexes no API docs, the GitHub org holds only starters and interview repos, and api.steppingblocks.com (a GraphQL app backend found by inference, not documented) was not exercised.
  evidence:
  - status: 200
    url: https://help.steppingblocks.com/llms.txt
  - status: 200
    url: https://www.steppingblocks.com/pricing
  - status: 200
    url: https://api.steppingblocks.com/
  - status: 200
    url: https://api.github.com/orgs/steppingblocks/repos
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Steppingblocks, Inc. (Atlanta, founded 2015) builds data-driven career and outcomes tools for colleges and universities: Digital Career Counselor for students (career path search, alumni outcomes, salary and skills insights, job board), and Graduate Outcomes, Graduate Explorer and AlumLink for institutional research, advancement and alumni relations. Institutions access it as a licensed, SAML SSO-enabled web application; no public developer API, SDK or API documentation is published.'
image: https://www.steppingblocks.com/hubfs/Steppingblocks%20Data-Driven%20Tools%20for%20Institutional%20and%20Student%20Success.jpg
layout: provider
modified: '2026-12-23'
name: Steppingblocks
nav: Providers
network: true
overview: 'Steppingblocks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Higher Education, Career Services, Alumni Outcomes, and Education Data.


  Steppingblocks'' developer surface includes getting-started guide, engineering blog, pricing, signup flow, support, and 15 more developer resources.'
plans:
- name: Steppingblocks Plans Pricing
  plan_count: 2
  slug: steppingblocks-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.8
      facet: regulatory
      mean: 18.4
      score: 23.7
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Steppingblocks Domain Security
  slug: steppingblocks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: steppingblocks
tags:
- Company
- Higher Education
- Career Services
- Alumni Outcomes
- Education Data
- Labor Market Analytics
- Student Success
website: https://www.steppingblocks.com
---
