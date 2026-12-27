---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Single unauthenticated endpoint that validates a remotely hosted SVG for BIMI suitability (SVG Tiny P/S). Described by the provider's own llms.txt as "the unauthenticated SVG validation endpoint", con
  name: makeBIMI SVG Validation API
  slug: makebimi-validation-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://makebimi.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/makebimi/well-known/makebimi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makebimi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/makebimi/security/makebimi-security.txt
  title: ''
  type: SecurityTxt
  url: security/makebimi-security.txt
- group: commercial
  href: https://artifacts.apis.io/makebimi/plans/makebimi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makebimi-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/makebimi/security/makebimi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/makebimi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/makebimi/security/makebimi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makebimi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/makebimi/llms/makebimi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makebimi-llms.txt
- group: auth
  href: https://artifacts.apis.io/makebimi/security/makebimi-security.txt
  title: ''
  type: SecurityPolicy
  url: security/makebimi-security.txt
- group: company
  title: ''
  type: Website
  url: https://makebimi.com
- group: docs
  title: ''
  type: Documentation
  url: https://makebimi.com/standard
- group: operate
  title: ''
  type: Support
  url: https://veribimi.com/services/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veribimi.com/privacy
- group: other
  href: https://artifacts.apis.io/makebimi/privacy/makebimi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/makebimi-privacy-policy.yml
created: '2026-08-21'
description: makeBIMI is a free web tool for preparing and validating brand logos for BIMI (Brand Indicators for Message Identification). It converts supported image inputs to SVG Tiny P/S, checks SVG suitability, audits a domain's DMARC configuration, and suggests a BIMI DNS TXT record. It does not issue certificates and does not guarantee mailbox-provider logo display. The public API is a single unauthenticated endpoint, GET /api/validate, for validating a remotely hosted SVG in an automated workflow. Operated alongside veriBIMI, an independent BIMI certificate-brokerage and implementation-support service, and DMARCSwiss, a Swiss-hosted DMARC monitoring service.
layout: provider
modified: '2026-09-03'
name: makeBIMI
nav: Providers
network: true
overview: 'makeBIMI is listed with 1 API on the [APIs.io](https://apis.io/) network: SVG Validation API. Tagged areas include BIMI, DMARC, Email Authentication, SVG, and brand indicators.


  makeBIMI''s developer surface includes pricing, documentation, support, and 10 more developer resources.'
plans:
- name: makeBIMI Plans Pricing
  plan_count: 1
  slug: makebimi-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 25.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 26.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/makebimi/makebimi-2026-09-02T150427.png
security:
- kind: domain-security
  name: makeBIMI Domain Security
  slug: makebimi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: makeBIMI Vulnerability Disclosure
  slug: makebimi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: makebimi
tags:
- BIMI
- DMARC
- Email Authentication
- SVG
- brand indicators
- SVG validation
website: https://makebimi.com
---
