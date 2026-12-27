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
api_count: 2
apis:
- description: CoWorkr's standard REST API for pulling workplace analytical data - historical and current occupancy, utilization and device records for WorkPoints, WorkSpace Counters, WorkHubs, WorkPlaces, FloorPlan
  name: CoWorkr REST API
  slug: coworkr-rest-api
- description: CoWorkr's real-time Stream API. Built on Node.js and DDP (the Meteor Distributed Data Protocol), it pushes utilization sensor updates as they happen - a raw feed used by partner workplace-experience a
  name: CoWorkr Stream API
  slug: coworkr-stream-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/r-zero/security/r-zero-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/r-zero-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/r-zero/security/r-zero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/r-zero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rzero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rzerosystems.zendesk.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://rzerosystems.zendesk.com/hc/en-us/sections/4408250694295-API
- group: operate
  title: ''
  type: Support
  url: https://rzerosystems.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://rzerosystems.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: Contact
  url: https://rzero.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://rzero.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://rzero.com/feed/
- group: start
  title: ''
  type: Login
  url: https://app.rzero.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rzero.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rzero.com/legal/privacy-policy/
- group: other
  title: ''
  type: EULA
  url: https://rzero.com/legal/end-user-license-agreement/
- group: auth
  title: ''
  type: Compliance
  url: https://rzero.com/security/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rzero.com/
- group: company
  title: ''
  type: Careers
  url: https://rzero.com/careers/
- group: design
  href: https://artifacts.apis.io/r-zero/lifecycle/r-zero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/r-zero-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/r-zero/conformance/r-zero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/r-zero-conformance.yml
- group: design
  href: https://artifacts.apis.io/r-zero/conventions/r-zero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/r-zero-conventions.yml
- group: design
  href: https://artifacts.apis.io/r-zero/data-model/r-zero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/r-zero-data-model.yml
- group: design
  href: https://artifacts.apis.io/r-zero/vocabulary/r-zero-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/r-zero-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/r-zero/packages/r-zero-packages.yml
  title: ''
  type: Packages
  url: packages/r-zero-packages.yml
- group: agent
  href: https://artifacts.apis.io/r-zero/llms/r-zero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/r-zero-llms.txt
- group: commercial
  href: https://artifacts.apis.io/r-zero/terms/r-zero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/r-zero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/r-zero/privacy/r-zero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/r-zero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/r-zero/compliance/r-zero-compliance.yml
  title: ''
  type: Attestations
  url: compliance/r-zero-compliance.yml
- group: other
  href: https://artifacts.apis.io/r-zero/eligibility/r-zero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/r-zero-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/r-zero/ai-preferences/r-zero-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/r-zero-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/r-zero/data-license/r-zero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/r-zero-data-license.yml
created: '2026-08-02'
description: 'R-Zero Systems is a San Francisco based building-intelligence company founded in 2020 that combines privacy-first occupancy sensors, indoor-air-quality monitoring and AI to autonomously optimize HVAC ventilation in commercial real estate, healthcare and higher-education buildings, claiming 20-40% HVAC energy savings without retrofits or capital investment. Its software platform, R-Zero Connect, turns raw sensor telemetry into occupancy analytics, space-utilization insights and portfolio reporting. R-Zero acquired the workplace-sensor company CoWorkr, whose platform still carries the company''s developer surface: a REST API for pulling historical workplace utilization data into BI tooling and a Node.js/DDP Stream API that pushes real-time occupancy events into reservation and workplace-experience applications (AgilQuest, Comfy, iOffice Hummingbird, Serraview, Teem, Tactic, Siemens). Both APIs are account-gated - documentation is served inside the authenticated application and
  access is granted on request - so no public OpenAPI, GraphQL, MCP or A2A surface is published.'
image: https://rzero.com/wp-content/uploads/2023/12/r-zero-logo-icon.png
layout: provider
modified: '2026-08-02'
name: R-Zero
nav: Providers
network: true
overview: 'R-Zero is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Buildings, Occupancy, Sensors, and IoT.


  R-Zero''s developer surface includes documentation, API reference, support, engineering blog, and 26 more developer resources.'
random_paper: 7
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.2
      score: 16.9
      weight: 0.15
    base: 28.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.0
    catalog_earned_first_party: 5.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 33.3
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 29.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/r-zero/r-zero-2026-09-02T152732.png
security:
- kind: domain-security
  name: R-Zero Domain Security
  slug: r-zero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: R-Zero Trust Center
  slug: r-zero-trust-center
  summary_line: SOC 2 Type II
slug: r-zero
tags:
- Company
- Smart Buildings
- Occupancy
- Sensors
- IoT
- Indoor Air Quality
- Energy Efficiency
- HVAC
- Analytics
- Commercial Real Estate
- Workplace
website: https://rzero.com/
---
