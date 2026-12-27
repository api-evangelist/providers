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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.threeflow.com/
- group: auth
  href: https://artifacts.apis.io/threeflow/security/threeflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threeflow-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/threeflow/llms/threeflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threeflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/threeflow/well-known/threeflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/threeflow-well-known.yml
- group: design
  href: https://artifacts.apis.io/threeflow/lifecycle/threeflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/threeflow-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.threeflow.com/
- group: auth
  href: https://artifacts.apis.io/threeflow/security/threeflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/threeflow-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.threeflow.com/
- group: company
  title: ''
  type: Blog
  url: https://www.threeflow.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.threeflow.com/customer-experience
- group: start
  title: ''
  type: Login
  url: https://broker.threeflow.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iubenda.com/terms-and-conditions/11825817
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/app/privacy-policy/11825817/legal
- group: commercial
  href: https://artifacts.apis.io/threeflow/terms/threeflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/threeflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/threeflow/privacy/threeflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/threeflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/threeflow/eligibility/threeflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/threeflow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/threeflow/data-license/threeflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/threeflow-data-license.yml
created: '2026-07-17'
description: ThreeFlow (WatchTower Technologies, Inc. dba ThreeFlow) is a benefits placement system (BPS) for employee-benefits brokers and insurance carriers, bringing quoting, RFPs, analysis, renewals, and presentation into one shared workflow. Its ThreeFlow Connect integration layer automates placement data flow across broker AMS, carrier, and partner systems. The platform reports $3.7B+ premium under management, 450+ broker locations, and 75+ certified carriers, and is SOC 2 Type 2 and HITRUST E1 certified. Developer documentation is partner-gated; a public status page monitors the Broker Portal, Carrier Portal, and API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/threeflow.png
layout: provider
modified: '2026-07-21'
name: ThreeFlow
nav: Providers
network: true
overview: 'ThreeFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Insurance, Employee Benefits, and Benefits Placement.


  ThreeFlow''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    base: 19.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/threeflow/threeflow-2026-09-02T163620.png
security:
- kind: domain-security
  name: ThreeFlow Domain Security
  slug: threeflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ThreeFlow Trust Center
  slug: threeflow-trust-center
  summary_line: SOC 2 Type 2, HITRUST E1
slug: threeflow
tags:
- Company
- Enterprise
- Insurance
- Employee Benefits
- Benefits Placement
- Insurance Technology
- Brokerage
- Carrier
website: https://www.threeflow.com/
---
