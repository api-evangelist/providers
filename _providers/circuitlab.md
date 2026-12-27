---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/circuitlab/security/circuitlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circuitlab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.circuitlab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.circuitlab.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://www.circuitlab.com/forums/
- group: company
  title: ''
  type: Blog
  url: https://www.circuitlab.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.circuitlab.com/accounts/upgrade/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.circuitlab.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.circuitlab.com/legal/
- group: commercial
  href: https://artifacts.apis.io/circuitlab/terms/circuitlab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/circuitlab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/circuitlab/privacy/circuitlab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/circuitlab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/circuitlab/eligibility/circuitlab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/circuitlab-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/circuitlab/ai-preferences/circuitlab-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/circuitlab-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/circuitlab/data-license/circuitlab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/circuitlab-data-license.yml
created: '2026-07-17'
description: CircuitLab, Inc. is an in-browser schematic capture and circuit simulation platform that lets engineers, students, educators, and hobbyists design and analyze analog and digital electronics systems before building a physical prototype. Running entirely in the browser with no installation, it offers schematic capture, mixed-signal SPICE-style simulation (DC, AC, transient, frequency-domain), custom device models and symbols, expression-based parameters, and shareable, exportable documentation. CircuitLab also publishes an electronics curriculum (CircuitLab Academy, the Ultimate Electronics textbook), community forums, and an electronics Q&A. It was surfaced as a portfolio company of a16z and Y Combinator. At the time of this enrichment pass CircuitLab publishes no public developer API, SDKs, or machine-readable API description, so this profile captures its public web identity only.
image: https://www.circuitlab.com/assets/images/og_logo.png
layout: provider
modified: '2026-07-18'
name: CircuitLab
nav: Providers
network: true
overview: 'CircuitLab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electronics, Circuit Simulation, Schematic Capture, and EDA.


  CircuitLab''s developer surface includes documentation, support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.68
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/circuitlab/circuitlab-2026-07-25T205414.png
security:
- kind: domain-security
  name: CircuitLab Domain Security
  slug: circuitlab-domain-security
  summary_line: TLSv1.2
slug: circuitlab
tags:
- Company
- Electronics
- Circuit Simulation
- Schematic Capture
- EDA
- Simulation
- Engineering
- Education
website: https://www.circuitlab.com/
---
