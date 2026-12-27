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
- group: company
  title: ''
  type: Website
  url: https://noda.ai
- group: company
  title: ''
  type: Blog
  url: https://noda.ai/insights
- group: start
  title: ''
  type: Login
  url: https://energy.noda.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noda.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noda.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/noda/llms/noda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noda-llms.txt
- group: auth
  href: https://artifacts.apis.io/noda/security/noda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noda-domain-security.yml
- group: design
  href: https://artifacts.apis.io/noda/conformance/noda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noda-conformance.yml
- group: auth
  href: https://artifacts.apis.io/noda/conformance/noda-conformance.yml
  title: ''
  type: Compliance
  url: conformance/noda-conformance.yml
- group: design
  href: https://artifacts.apis.io/noda/lifecycle/noda-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/noda-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/noda/terms/noda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noda/privacy/noda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noda/eligibility/noda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noda-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/noda/data-license/noda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noda-data-license.yml
created: '2026-07-17'
description: Noda (formerly Infogrid) is an agentic AI platform for commercial real estate building operations. It functions as an always-on AI virtual building engineer that connects to a portfolio's building management systems (BMS), IoT, weather, and utility data, continuously detects faults and energy waste, identifies root causes, generates quantified savings recommendations, and executes authorized setpoint and load adjustments — tying every action to measured, audit-ready ROI. The platform processes 100M+ data points daily and reports 15-25% annual energy reduction across deployed assets. Trusted by owners and operators of 400M+ square feet including Hilton, JLL, CBRE, Macerich, Cousins, DivcoWest and Salesforce. ISO 27001 certified and hosted on AWS in the United States. Backed by Northzone. Noda exposes no public developer API; onboarding is enterprise/demo-based.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/noda.png
layout: provider
modified: '2026-07-20'
name: Noda
nav: Providers
network: true
overview: 'Noda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, AI Agents, Building Operations, and Commercial Real Estate.


  Noda''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 13.2
      score: 15.9
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noda/noda-2026-08-07T185414.png
security:
- kind: domain-security
  name: Noda Domain Security
  slug: noda-domain-security
  summary_line: TLSv1.3 · DMARC
slug: noda
tags:
- Company
- Enterprise
- AI Agents
- Building Operations
- Commercial Real Estate
- Energy Management
- Smart Buildings
- PropTech
- Building Automation
- Sustainability
website: https://noda.ai
---
