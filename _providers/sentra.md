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
  url: https://www.sentra.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sentra.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sentra.io/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sentra.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sentra.io/
- group: auth
  href: https://artifacts.apis.io/sentra/security/sentra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentra-domain-security.yml
created: '2026-07-17'
description: Sentra is a cloud-native data security platform (DSPM) that discovers, classifies, and governs sensitive data at petabyte scale across cloud and SaaS environments, with a focus on AI-readiness and preventing sensitive data exposure. The platform gives security teams visibility into where data lives, reduces data sprawl, and monitors data access and posture. Sentra was surfaced as a portfolio company of Bessemer Venture Partners. It operates a public Trust Center but does not publish a public developer API, SDKs, or open documentation; its product documentation is gated behind an authenticated application login.
image: https://www.sentra.io/favicon.ico
layout: provider
modified: '2026-07-21'
name: Sentra
nav: Providers
network: true
overview: 'Sentra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Data Security, DSPM, and Data Security Posture Management.


  Sentra''s developer surface includes pricing, engineering blog, and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sentra/sentra-2026-09-02T154935.png
security:
- kind: domain-security
  name: Sentra Domain Security
  slug: sentra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sentra Trust Center
  slug: sentra-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, TX-RAMP Level 2, GDPR
slug: sentra
tags:
- Company
- Cybersecurity
- Data Security
- DSPM
- Data Security Posture Management
- Cloud Security
- Data Classification
- AI Security
website: https://www.sentra.io/
---
