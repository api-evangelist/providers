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
  url: https://www.protectt.ai/
- group: company
  title: ''
  type: Blog
  url: https://feeds.protectt.ai/blog
- group: auth
  title: ''
  type: Compliance
  url: https://protectt.ai/feeds/service/app-security
- group: design
  href: https://artifacts.apis.io/protectt-ai/conformance/protectt-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/protectt-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/protectt-ai/security/protectt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protectt-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/protectt-ai/compliance/protectt-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/protectt-ai-compliance.yml
created: '2026-07-17'
description: Protectt.ai (Protectt.ai Labs Pvt Ltd) is an AI-native, full-stack mobile application security and fraud-control platform for Android and iOS. Its products — AppProtectt (RASP with 100+ runtime protections against hooking, spoofing, reverse engineering, tampering, MITM and SMS exploitation), SDKProtectt (SDK hardening/obfuscation), and ApiProtectt (API security) — embed as a lightweight SDK with zero performance overhead and no disruption to release cycles. The company targets banking, financial services and regulated enterprises (RBL Bank, Yes Bank, BSE, Bajaj Finserv, LIC), is ISO 27001 / ISO 42001 / ISO 22301 and PCI DSS certified, and aligns to RBI, SEBI and NPCI security mandates. It is headquartered in Mumbai with offices in Dover (Delaware, US) and Dubai (UAE). Protectt.ai ships enterprise SDKs to customers rather than a public developer portal or open API — no OpenAPI, SDK registry package, or public API reference is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/protectt-ai.png
layout: provider
modified: '2026-07-20'
name: Protectt AI
nav: Providers
network: true
overview: 'Protectt AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Mobile App Security, RASP, and Application Security.


  Protectt AI''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 9.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/protectt-ai/protectt-ai-2026-09-02T152236.png
security:
- kind: domain-security
  name: Protectt AI Domain Security
  slug: protectt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: protectt-ai
tags:
- Company
- Artificial Intelligence
- Mobile App Security
- RASP
- Application Security
- Fraud Prevention
- API Security
- Fintech
- Cybersecurity
website: https://www.protectt.ai/
---
