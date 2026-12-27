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
  href: https://artifacts.apis.io/airpim/hosts/airpim-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airpim-hosts.yml
- group: auth
  href: https://artifacts.apis.io/airpim/security/airpim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airpim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airpim.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.airpim.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.airpim.com/en/software/openbridge
- group: docs
  title: ''
  type: APIReference
  url: https://www.airpim.com/en/software/openbridge
- group: start
  title: ''
  type: GettingStarted
  url: https://www.airpim.com/en/home
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airpim.com/en/store/openbridge
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airpim.com/en/documents/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airpim.com/en/documents/privacy
- group: commercial
  href: https://artifacts.apis.io/airpim/terms/airpim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airpim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airpim/privacy/airpim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airpim-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airpim/eligibility/airpim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airpim-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/airpim/data-license/airpim-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airpim-data-license.yml
coverage:
  checked: '2026-10-19'
  detail: No public API specification or developer program was found; attempts to fetch OpenAPI files returned errors.
  evidence:
  - status: 502
    url: https://api.airpim.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-19'
description: Openbridge, operating under the brand Airpim, provides intelligent software solutions that transform data into a competitive advantage. Their platform offers modular, scalable components for data integration, automation, and analytics, serving various industries such as sales, production, logistics, and supervision. The company emphasizes rapid deployment, flexibility, and user-friendly interfaces to help businesses maintain clean, structured data and adapt to evolving needs.
image: https://www.airpim.com/assets/web_site_airpim_v1/files/airpim-share.jpg
layout: provider
modified: '2026-10-19'
name: Openbridge
nav: Providers
network: true
overview: 'Openbridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Integration, Automation, Analytics, Modular Software, and Openbridge.


  Openbridge''s developer surface includes documentation, API reference, getting-started guide, pricing, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 19.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airpim/airpim-2026-11-03T120532.png
security:
- kind: domain-security
  name: Openbridge Domain Security
  slug: airpim-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: airpim
tags:
- Data Integration
- Automation
- Analytics
- Modular Software
- Openbridge
website: https://www.airpim.com/en/
---
