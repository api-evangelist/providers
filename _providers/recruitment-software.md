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
  href: https://artifacts.apis.io/recruitment-software/llms/recruitment-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recruitment-software-llms.txt
- group: other
  href: https://artifacts.apis.io/recruitment-software/hosts/recruitment-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recruitment-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/recruitment-software/vendors/recruitment-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recruitment-software-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.recruitment-software.co.uk/about-us/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.recruitment-software.co.uk/services/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recruitment-software.co.uk/about-us/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.recruitment-software.co.uk/tag/news/
- group: company
  title: ''
  type: Blog
  url: https://www.recruitment-software.co.uk/resources/blog/
- group: auth
  href: https://artifacts.apis.io/recruitment-software/security/recruitment-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recruitment-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recruitment-software.co.uk/
- group: commercial
  href: https://artifacts.apis.io/recruitment-software/terms/recruitment-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recruitment-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recruitment-software/privacy/recruitment-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recruitment-software-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recruitment-software/eligibility/recruitment-software-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recruitment-software-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/recruitment-software/data-license/recruitment-software-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/recruitment-software-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://recruitment-software.co.uk/
  reason: no-developer-program
  state: none
created: '2026-10-18'
description: Eclipse Software provides a fully integrated recruitment software solution, offering products such as Eclipse 4 Temp and Perm Recruitment CRM, Eclipse Core solutions for permanent recruitment, and Eclipse Cloud hosted services. Their platform supports sectors including construction, education, healthcare, hospitality, and industrial, and includes services like implementation, consultancy, training, and support. The company emphasizes a comprehensive approach to recruitment management and partners with firms like Sage and Merit Software.
image: https://www.recruitment-software.co.uk/wp-content/uploads/2023/09/ECLIPSE-MOBILE-HOME-PAGE-IMAGE-24.webp
layout: provider
modified: '2026-10-18'
name: Eclipse Software
nav: Providers
network: true
overview: 'Eclipse Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Software, Human Resources, and Software-as-a-Service.


  Eclipse Software''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 13.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/recruitment-software/recruitment-software-2026-11-03T142057.png
security:
- kind: domain-security
  name: Eclipse Software Domain Security
  slug: recruitment-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recruitment-software
tags:
- Company
- Recruiting
- Software
- Human Resources
- Software-as-a-Service
website: https://recruitment-software.co.uk/
---
