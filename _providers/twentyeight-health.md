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
- group: design
  href: https://artifacts.apis.io/twentyeight-health/lifecycle/twentyeight-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/twentyeight-health-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/twentyeight-health/hosts/twentyeight-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/twentyeight-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/twentyeight-health/integrations/twentyeight-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/twentyeight-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/twentyeight-health/vendors/twentyeight-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/twentyeight-health-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.twentyeighthealth.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.twentyeighthealth.com/sex-health-guide-category/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TwentyeightHealth
- group: auth
  href: https://artifacts.apis.io/twentyeight-health/security/twentyeight-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twentyeight-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.twentyeighthealth.com/
- group: company
  title: ''
  type: About
  url: https://www.twentyeighthealth.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.twentyeighthealth.com/sex-health-guide
- group: operate
  title: ''
  type: Support
  url: https://www.twentyeighthealth.com/faq
- group: operate
  title: ''
  type: Contact
  url: https://www.twentyeighthealth.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.twentyeighthealth.com/career
- group: company
  title: ''
  type: Partners
  url: https://www.twentyeighthealth.com/partnerships/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.twentyeighthealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twentyeighthealth.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/twentyeight-health
created: '2026-12-24'
description: Twentyeight Health is a US women's telehealth company offering online care with licensed providers for birth control, emergency contraception, abortion pills, UTIs, herpes and STI treatment, prescription skincare, weight care, PCOS, prenatal and postpartum care, with prescriptions delivered or picked up at local pharmacies. It accepts insurance and Medicaid in all 50 states and partners with health plans and brands to offer no-cost care. No public developer API or documentation is published on its website.
image: https://cdn.prod.website-files.com/6167603546bbce1fb989bab3/663beb8b2eda75f50fc9f7f9_presentation-card-img.jpg
layout: provider
modified: '2026-12-24'
name: Twentyeight Health
nav: Providers
network: true
overview: 'Twentyeight Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Women''s Health, and Reproductive Health.


  Twentyeight Health''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: Twentyeight Health Plans Pricing
  plan_count: 0
  slug: twentyeight-health-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Twentyeight Health Rate Limits
  slug: twentyeight-health-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 19.0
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
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Twentyeight Health Domain Security
  slug: twentyeight-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: twentyeight-health
tags:
- Company
- Healthcare
- Telehealth
- Women's Health
- Reproductive Health
- Prescriptions
- Digital Health
website: https://www.twentyeighthealth.com/
---
