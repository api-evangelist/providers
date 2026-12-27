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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.uptimehealth.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uptimehealth.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.uptimehealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.uptimehealth.com/contact-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://wiki.uptimehealth.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uptimehealth.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uptimehealth.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://uptimecontroller.com/app/login
- group: auth
  href: https://artifacts.apis.io/uptimehealth/security/uptimehealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptimehealth-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/uptimehealth/llms/uptimehealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uptimehealth-llms.txt
- group: commercial
  href: https://artifacts.apis.io/uptimehealth/terms/uptimehealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uptimehealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uptimehealth/privacy/uptimehealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uptimehealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uptimehealth/eligibility/uptimehealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uptimehealth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/uptimehealth/data-license/uptimehealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uptimehealth-data-license.yml
created: '2026-07-17'
description: UptimeHealth is a healthcare operations platform for managing medical equipment service, compliance documentation, and facility maintenance across dental, medical, and veterinary practices from a single dashboard. The platform tracks devices, automates compliance tasks and logs, and coordinates repair service requests, reporting 73,000+ devices protected across 6,000+ facilities. UptimeHealth publishes no public developer API, SDKs, or API documentation — its platform (uptimecontroller.com) is a closed SaaS application.
image: https://cdn.prod.website-files.com/66f405a237adee7cf0668f38/673d36a5208af85e8731e9fb_Elevating%20Your%20Equipment%20Ownership%20Experience.png
layout: provider
modified: '2026-07-21'
name: UptimeHealth
nav: Providers
network: true
overview: 'UptimeHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Dental, Medical Equipment, and Compliance.


  UptimeHealth''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.21
  coverage:
    artifact_dirs: 12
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
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uptimehealth/uptimehealth-2026-09-02T165135.png
security:
- kind: domain-security
  name: UptimeHealth Domain Security
  slug: uptimehealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uptimehealth
tags:
- Company
- Healthcare
- Dental
- Medical Equipment
- Compliance
- Facilities Management
- Equipment Maintenance
website: https://www.uptimehealth.com/
---
