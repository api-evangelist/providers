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
  href: https://artifacts.apis.io/avathon/security/avathon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avathon-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/avathon/llms/avathon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avathon-llms.txt
- group: company
  title: ''
  type: Website
  url: https://avathon.com/
- group: other
  title: ''
  type: Platform
  url: https://avathon.com/platform-2/
- group: other
  title: ''
  type: Solutions
  url: https://avathon.com/solutions/
- group: company
  title: ''
  type: Blog
  url: https://avathon.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://support.avathon.com/help
- group: operate
  title: ''
  type: ContactUs
  url: https://avathon.com/contact-us-2/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avathon.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avathon.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://avathon.com/cookie-policy/
- group: other
  title: ''
  type: Resources
  url: https://avathon.com/resources/
- group: other
  title: ''
  type: CaseStudies
  url: https://avathon.com/case-studies/
- group: other
  title: ''
  type: Glossary
  url: https://avathon.com/ai-glossary/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avathonai/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/avathon-stock
- group: commercial
  href: https://artifacts.apis.io/avathon/terms/avathon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avathon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avathon/privacy/avathon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avathon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avathon/eligibility/avathon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avathon-eligibility.yml
coverage:
  checked: '2026-08-06'
  detail: Avathon's entire documentation surface is the HubSpot-hosted help centre at support.avathon.com/help, which 307-redirects to /_hcms/mem/login — there is no docs., developer. or api. host in DNS at all, and the Industrial AI Platform's "application development SDK and APIs" are named only in marketing copy.
  evidence:
  - status: 307
    url: https://support.avathon.com/help
  - status: 404
    url: https://avathon.com/openapi.json
  - status: 404
    url: https://avathon.com/.well-known/agent-card.json
  - status: 0
    url: https://docs.avathon.com/
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: Avathon — formerly SparkCognition, rebranded in November 2024 — is an industrial AI company whose Industrial AI Platform combines a data platform, industrial digital twin, AI modeling and application development layers to bring predictive maintenance, asset performance management, visual intelligence and autonomy to physical operations. Its solutions span renewables, oil and gas, power and utilities, manufacturing, mining, aerospace and defense, maritime, rail, aviation, logistics, warehousing and retail, with named offerings including Asset Performance Management, Visual AI / Visual Intelligence, Autonomy for Health, Safety and Environment, the Digital Maintenance Advisor and the Multidomain Awareness Advisor. The platform is sold and delivered as an enterprise engagement — marketing material references an application development SDK and APIs, but no public developer portal, API reference or machine-readable specification is published; the only documentation surface, support.avathon.com/help,
  redirects to a HubSpot member login. Avathon is backed by investors including Temasek, Verizon Ventures and Boeing, and is headquartered in Silicon Valley after relocating from Austin, Texas.
image: https://avathon.com/wp-content/uploads/2024/10/avathon-logo-1100.png
layout: provider
modified: '2026-08-06'
name: Avathon
nav: Providers
network: true
overview: 'Avathon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Industrial AI, Predictive Maintenance, and Asset Performance Management.


  Avathon''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 13.2
      score: 7.6
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avathon/avathon-2026-08-07T162012.png
security:
- kind: domain-security
  name: Avathon Domain Security
  slug: avathon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: avathon
tags:
- Company
- Artificial Intelligence
- Industrial AI
- Predictive Maintenance
- Asset Performance Management
- Computer Vision
- Digital Twin
- Renewable Energy
- Oil and Gas
- Manufacturing
- Aerospace and Defense
- Logistics
website: https://avathon.com/
---
