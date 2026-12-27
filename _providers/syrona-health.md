---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://syronahealth.com/security/
- group: auth
  href: https://artifacts.apis.io/syrona-health/security/syrona-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/syrona-health-trust-center.yml
- group: other
  href: https://artifacts.apis.io/syrona-health/hosts/syrona-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/syrona-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/syrona-health/vendors/syrona-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/syrona-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/syrona-health/security/syrona-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syrona-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syronahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://syronahealth.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://syronahealth.com/news
- group: operate
  title: ''
  type: Support
  url: https://syronahealth.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syronahealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syronahealth.com/terms-and-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/syronahealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/syronahealth
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://syronahealth.com/privacy-policy/
- group: other
  title: ''
  type: DataResidency
  url: https://syronahealth.com/security/
coverage:
  checked: '2026-12-24'
  detail: Syrona Health sells its Sora virtual-clinic benefit to employers through 'Book a demo'; syronahealth.com has no developer, API or integrations page (/developers, /api, /integrations, /llms.txt all 404), api.syronahealth.com does not resolve, and its GitHub org holds no public repositories.
  evidence:
  - status: 200
    url: https://syronahealth.com/
  - status: 404
    url: https://syronahealth.com/developers
  - status: 404
    url: https://syronahealth.com/api
  - status: 404
    url: https://syronahealth.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Syrona Health (Syrona Limited) is a UK and US digital health company, backed by Y Combinator, that provides gender-inclusive employee-wellbeing benefits to employers and insurers. Its Sora virtual health clinic app offers one-to-one virtual consultations, at-home diagnostic tests, symptom and health tracking, personalised care plans and medically reviewed resources across fertility, PCOS, endometriosis, menopause, men's health, parent support and cancer. No public developer API is published.
image: https://syronahealth.com/icons/icon-512x512.png
layout: provider
modified: '2026-12-24'
name: Syrona Health
nav: Providers
network: true
overview: 'Syrona Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Women''s Health, and Employee Benefits.


  Syrona Health''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Syrona Health Plans Pricing
  plan_count: 0
  slug: syrona-health-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 12.1
      score: 18.4
      weight: 0.15
    base: 12.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Syrona Health Domain Security
  slug: syrona-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Syrona Health Trust Center
  slug: syrona-health-trust-center
  summary_line: ISO 27001, CQC Registered, Class I Medical Device - UKCA & CE Mark
slug: syrona-health
tags:
- Company
- Healthcare
- Digital Health
- Women's Health
- Employee Benefits
- Telehealth
- Wellbeing
website: https://syronahealth.com/
---
