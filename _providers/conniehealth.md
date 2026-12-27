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
  href: https://artifacts.apis.io/conniehealth/hosts/conniehealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conniehealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/conniehealth/vendors/conniehealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conniehealth-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conniehealth.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://www.conniehealth.com/blog/sign-up-for-medicare/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conniehealth.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.conniehealth.com/blog/
- group: auth
  href: https://artifacts.apis.io/conniehealth/security/conniehealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conniehealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.conniehealth.com
- group: commercial
  href: https://artifacts.apis.io/conniehealth/terms/conniehealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conniehealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conniehealth/privacy/conniehealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conniehealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conniehealth/eligibility/conniehealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conniehealth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/conniehealth/data-license/conniehealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conniehealth-data-license.yml
coverage:
  checked: '2026-10-10'
  detail: Connie Health website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.conniehealth.com
  reason: no-developer-program
  state: none
created: '2026-10-10'
description: Conniehealth is a Medicare advisory service that helps individuals find and enroll in Medicare plans. It offers personalized assistance through licensed agents, provides educational resources, and maintains a blog with guides on enrollment periods, plan options, and costs. The company operates a consumer‑focused website offering tools to compare plans, locate local agents, and access FAQs, aiming to simplify Medicare decision‑making for seniors across the United States.
image: https://www.conniehealth.com/wp-content/uploads/2024/04/connie-health.png
layout: provider
modified: '2026-10-10'
name: Conniehealth
nav: Providers
network: true
overview: 'Conniehealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medicare, Health, Insurance, and Advisory.


  Conniehealth''s developer surface includes signup flow, engineering blog, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conniehealth/conniehealth-2026-11-03T125136.png
security:
- kind: domain-security
  name: Conniehealth Domain Security
  slug: conniehealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conniehealth
tags:
- Company
- Medicare
- Health
- Insurance
- Advisory
website: https://www.conniehealth.com
---
