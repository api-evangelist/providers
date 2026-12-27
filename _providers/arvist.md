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
  url: https://arvist.ai/
- group: company
  title: ''
  type: About
  url: https://arvist.ai/company/
- group: company
  title: ''
  type: Blog
  url: https://arvist.ai/blogs/
- group: operate
  title: ''
  type: Support
  url: https://arvist.ai/talk-to-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arvist.ai/terms-and-condition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arvist.ai/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arvist/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCSDO45jror9y2BxdxALdGww
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/7AcDVuwbWB
- group: agent
  href: https://artifacts.apis.io/arvist/llms/arvist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arvist-llms.txt
- group: auth
  href: https://artifacts.apis.io/arvist/security/arvist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arvist-domain-security.yml
- group: design
  href: https://artifacts.apis.io/arvist/conformance/arvist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arvist-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://arvist.ai/
- group: commercial
  href: https://artifacts.apis.io/arvist/terms/arvist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arvist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arvist/privacy/arvist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arvist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arvist/compliance/arvist-compliance.yml
  title: ''
  type: Attestations
  url: compliance/arvist-compliance.yml
- group: other
  href: https://artifacts.apis.io/arvist/eligibility/arvist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arvist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arvist/ai-preferences/arvist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arvist-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arvist/data-license/arvist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arvist-data-license.yml
created: '2026-07-17'
description: Arvist AI is a Chicago-based computer-vision platform for warehouse and supply-chain operations that turns existing cameras, scanners, and WMS/ERP data into automated quality control, safety and compliance monitoring, load verification, inbound shipment inspection, and freight-claims management. The system deploys on-premise edge servers, integrates with 80+ leading WMS and ERP platforms without new hardware, and detects damage, defects, unsafe behavior, and outbound shipping errors in real time. Backed by Techstars, Arvist is ISO 27001 certified and SOC 2 Type I compliant. This profile was added to the API Evangelist network as a portfolio lead and enriched from Arvist's public web surface; the company currently publishes no public developer API or OpenAPI.
image: https://arvist.ai/wp-content/uploads/2024/10/Arvist-Logo.svg
layout: provider
modified: '2026-07-18'
name: Arvist
nav: Providers
network: true
overview: 'Arvist is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Computer Vision, Artificial Intelligence, Warehouse, and Supply Chain.


  Arvist''s developer surface includes engineering blog, support, YouTube channel, and 16 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    base: 17.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arvist/arvist-2026-07-25T201350.png
security:
- kind: domain-security
  name: Arvist Domain Security
  slug: arvist-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arvist
tags:
- Company
- Computer Vision
- Artificial Intelligence
- Warehouse
- Supply Chain
- Logistics
- Quality Control
- Safety and Compliance
website: https://arvist.ai/
---
