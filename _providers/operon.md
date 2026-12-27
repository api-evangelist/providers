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
- group: auth
  href: https://artifacts.apis.io/operon/security/operon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/operon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.operonsolutions.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.operonsolutions.com/en/blog
- group: start
  title: ''
  type: Login
  url: https://www.operonsolutions.com/en/signin
- group: operate
  title: ''
  type: Support
  url: https://www.operonsolutions.com/en#contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.operonsolutions.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.operonsolutions.com/en/privacy
- group: commercial
  href: https://artifacts.apis.io/operon/terms/operon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/operon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/operon/privacy/operon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/operon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/operon/eligibility/operon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/operon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/operon/ai-preferences/operon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/operon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/operon/data-license/operon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/operon-data-license.yml
created: '2026-07-17'
description: Operon is an AI-powered manufacturing intelligence platform (Y Combinator S2026) that turns P&IDs (Piping & Instrumentation Diagrams), schematics, datasheets, and scanned engineering documents into one structured, queryable model of a plant. Its P&ID Recognition detects equipment, instruments, valves, and piping symbols across ISA, ISO, and proprietary symbology; its P&ID Agent generates standards-compliant diagrams from text, simulation data, or sketches; and Knowledge Chat lets engineers query plant documentation in natural language and build agentic workflows for safety, compliance, HAZOP/PHA, EHS, material take-offs, brownfield digitization, and management-of-change. Operon exports structured DEXPI data and offers cloud and on-premise deployment with encryption, role-based access control, and audit trails. As of July 2026 the product is in private beta (pid.operonsolutions.com) and publishes no public API.
image: https://www.operonsolutions.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Operon
nav: Providers
network: true
overview: 'Operon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Industrial, Engineering, and Artificial Intelligence.


  Operon''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/operon/operon-2026-08-07T190716.png
security:
- kind: domain-security
  name: Operon Domain Security
  slug: operon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: operon
tags:
- Company
- Manufacturing
- Industrial
- Engineering
- Artificial Intelligence
- P&ID
- Process Industries
- Chemical Engineering
- Data Intelligence
- DEXPI
website: https://www.operonsolutions.com/en
---
