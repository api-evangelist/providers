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
  type: About
  url: https://acerta.ai/about
- group: auth
  href: https://artifacts.apis.io/acerta/security/acerta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acerta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acerta.ai/
- group: company
  title: ''
  type: Blog
  url: https://acerta.ai/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://acerta.ai/news/feed/
- group: operate
  title: ''
  type: Support
  url: https://acerta.ai/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acerta.ai/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/acerta/llms/acerta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acerta-llms.txt
- group: design
  href: https://artifacts.apis.io/acerta/conformance/acerta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acerta-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://acerta.ai/news/acerta-achieves-soc-2-type-1-certification/
- group: other
  href: https://artifacts.apis.io/acerta/privacy/acerta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acerta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acerta/compliance/acerta-compliance.yml
  title: ''
  type: Attestations
  url: compliance/acerta-compliance.yml
created: '2026-07-17'
description: Acerta (Acerta Analytics Solutions Inc.) is a Canadian industrial-AI company whose LinePulse platform delivers AI-driven manufacturing quality analytics for discrete manufacturing. Founded in 2017 in Kitchener-Waterloo, Ontario, Acerta helps Tier-1 automotive and powertrain manufacturers detect defects early, reduce scrap and rework, and root-cause complex production issues in real time. LinePulse replaces statistical process control software, spreadsheets, and custom querying tools with real-time SPC, predictive monitoring, and machine-learning root-cause analysis, and ingests production data through a proprietary secure ingestion API. The platform is built on Microsoft Azure, is SOC 2 Type 1 certified, and is proven across 300+ production lines in 12 countries with customers including BorgWarner, Dana, Linamar, Ford, ZF, Ballard, and BMW. Acerta is a Techstars-backed portfolio company. Acerta exposes no public developer API, OpenAPI specification, self-serve sign-up, or SDKs;
  integration is delivered through enterprise deployment with the LinePulse ingestion API.
image: https://acerta.ai/wp-content/uploads/2025/11/cropped-Acerta-favicon-192x192.png
layout: provider
modified: '2026-07-18'
name: Acerta
nav: Providers
network: true
overview: 'Acerta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Analytics, Artificial Intelligence, and Machine Learning.


  Acerta''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acerta/acerta-2026-07-25T181451.png
security:
- kind: domain-security
  name: Acerta Domain Security
  slug: acerta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acerta
tags:
- Company
- Manufacturing
- Analytics
- Artificial Intelligence
- Machine Learning
- Quality
- Automotive
- Industrial IoT
- Predictive Analytics
website: https://acerta.ai/
---
