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
  href: https://artifacts.apis.io/dmi/llms/dmi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dmi-llms.txt
- group: agent
  href: https://artifacts.apis.io/dmi/well-known/dmi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dmi-well-known.yml
- group: other
  href: https://artifacts.apis.io/dmi/hosts/dmi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dmi-hosts.yml
- group: other
  href: https://artifacts.apis.io/dmi/vendors/dmi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dmi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dminc.com/policies/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dminc.com/policies/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://dminc.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://dminc.com/leadership/
- group: auth
  href: https://artifacts.apis.io/dmi/security/dmi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dmi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dminc.com/
- group: commercial
  href: https://artifacts.apis.io/dmi/terms/dmi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dmi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dmi/privacy/dmi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dmi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dmi/eligibility/dmi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dmi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dmi/data-license/dmi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dmi-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://dminc.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Digital Transformation Services (DMI) provides AI, data, cloud, cybersecurity, and application development solutions for public and private sector clients. Their offerings include AI trust and risk management, data fabric, generative AI, API management, and modernized digital engineering, aiming to enhance transparency, security, and operational efficiency across enterprises.
layout: provider
modified: '2026-10-23'
name: DMI
nav: Providers
network: true
overview: DMI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Transformation, Artificial Intelligence, Cloud Services, Cybersecurity, and Data Analytics.
random_paper: 34
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dmi/dmi-2026-11-03T130824.png
security:
- kind: domain-security
  name: DMI Domain Security
  slug: dmi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dmi
tags:
- Digital Transformation
- Artificial Intelligence
- Cloud Services
- Cybersecurity
- Data Analytics
website: https://dminc.com/
---
