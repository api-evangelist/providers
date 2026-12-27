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
  href: https://artifacts.apis.io/cecelia-health/hosts/cecelia-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cecelia-health-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ceceliahealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ceceliahealth.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.ceceliahealth.com/blog/
- group: auth
  href: https://artifacts.apis.io/cecelia-health/security/cecelia-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cecelia-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ceceliahealth.com/
- group: commercial
  href: https://artifacts.apis.io/cecelia-health/terms/cecelia-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cecelia-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cecelia-health/privacy/cecelia-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cecelia-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cecelia-health/eligibility/cecelia-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cecelia-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cecelia-health/data-license/cecelia-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cecelia-health-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: No machine‑readable API contract (OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL) was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://www.ceceliahealth.com/contact-us/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Cecelia Health provides virtual, human-centered care solutions focused on integrated cardiometabolic management, GLP‑1 clinical support, and lifestyle‑driven weight management for employers. Their platform offers patient support services for pharma partners and delivers insights for individuals, combining technology with personalized care to improve health outcomes across populations.
layout: provider
modified: '2026-10-07'
name: Cecelia Health
nav: Providers
network: true
overview: 'Cecelia Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Virtual Care, Cardiometabolic Care, GLP‑1 Support, Employer Solutions, and Pharma Patient Support.


  Cecelia Health''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.37
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 10.4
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cecelia-health/cecelia-health-2026-11-03T123548.png
security:
- kind: domain-security
  name: Cecelia Health Domain Security
  slug: cecelia-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cecelia-health
tags:
- Virtual Care
- Cardiometabolic Care
- GLP‑1 Support
- Employer Solutions
- Pharma Patient Support
website: https://www.ceceliahealth.com/
---
