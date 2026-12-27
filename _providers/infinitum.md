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
api_count: 1
apis:
- description: An HTTP/JSON API over Infinitum's Motor Selection Tool (MST) and Fan Selection Tool (FST), documented by Infinitum for third-party integration with BMS, design software and internal tools. Infinitum's
  name: Infinitum Selection Tools API
  slug: infinitum-selection-tools-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/infinitum/security/infinitum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinitum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goinfinitum.com/
- group: operate
  title: ''
  type: Support
  url: https://support.goinfinitum.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://goinfinitum.com/resources/infinitum-blog/
- group: start
  title: ''
  type: SignUp
  url: https://mst.goinfinitum.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goinfinitum.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goinfinitum.com/terms/
- group: design
  href: https://artifacts.apis.io/infinitum/conformance/infinitum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinitum-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infinitum/llms/infinitum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinitum-llms.txt
- group: commercial
  href: https://artifacts.apis.io/infinitum/plans/infinitum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infinitum-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/infinitum/terms/infinitum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infinitum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infinitum/privacy/infinitum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infinitum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infinitum/eligibility/infinitum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infinitum-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/infinitum/data-license/infinitum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infinitum-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: Infinitum documents a Motor/Fan Selection Tool JSON API and names three endpoints, but the reference at https://mst.goinfinitum.com/docs/api 307-redirects to a sign-in and the company's own support article states that detailed API documentation requires a signed NDA and a case-by-case commercial agreement, so endpoint URLs, schemas and credentials are issued only to contracted customers.
  evidence:
  - status: 307
    url: https://mst.goinfinitum.com/docs/api
  - status: 200
    url: https://support.goinfinitum.com/hc/en-us/articles/52467614888851-Fan-Selection-Tool-FST-External-Integration-with-Third-Party-Applications
  - status: 404
    url: https://goinfinitum.com/openapi.json
  - status: 404
    url: https://goinfinitum.com/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-08-23'
description: 'Infinitum (formerly Infinitum Electric) is an Austin, Texas motor manufacturer, founded in 2016 by Ben Schuler, that builds the Aircore EC+ family of air-core printed-circuit-board (PCB) stator electric motors along with integrated fan and pump systems, Active Front End (AFE) drives, power generation packages and off-road traction motors for data centers, commercial and industrial buildings, water and wastewater treatment, agriculture and mobility. Its software surface is operator tooling rather than a developer platform: the I-con motor control application for commissioning, monitoring and diagnostics, a browser-based Motor Selection Tool (MST) and Fan Selection Tool (FST), an IoT kit for telemetry, and BACnet, Modbus and analog/digital field integration on the motor itself. Infinitum does document an HTTP API for the selection tools - fan selection, motor selection and fan chart endpoints - but the reference is served behind an account sign-in and the company states that
  detailed API documentation and advanced integration require a signed NDA and a commercial agreement, so no public contract is reachable.'
image: https://goinfinitum.com/wp-content/uploads/2022/08/cropped-InfinitumLogo-Color-Horz-RGB-425.png
layout: provider
modified: '2026-08-23'
name: Infinitum
nav: Providers
network: true
overview: 'Infinitum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Motors, Manufacturing, Industrial Automation, and Building Automation.


  Infinitum''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
plans:
- name: Infinitum Plans Pricing
  plan_count: 0
  slug: infinitum-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.05
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 19.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infinitum/infinitum-2026-09-02T145851.png
security:
- kind: domain-security
  name: Infinitum Domain Security
  slug: infinitum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infinitum
tags:
- Company
- Electric Motors
- Manufacturing
- Industrial Automation
- Building Automation
- Data Center
- HVAC
- Energy Efficiency
- IoT
- Hardware
website: https://goinfinitum.com/
---
