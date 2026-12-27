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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/allus-ai/conformance/allus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allus-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/allus-ai/hosts/allus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/allus-ai/vendors/allus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allus-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/allus-ai/security/allus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.allus.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.allus.ai
- group: company
  title: ''
  type: Newsroom
  url: https://www.allus.ai/news
- group: operate
  title: ''
  type: Contact
  url: https://www.allus.ai/connect.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allus.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allus.ai/terms.html
created: '2026-12-09'
description: 'Allus AI is an Atlanta, Georgia based company (backed by Y Combinator) building industrial intelligence for manufacturing: vision foundation models that see the work, understand it over time and run where the work happens, built for real-world latency, reliability and compute constraints. Its model family includes AllusONE (perception, reasoning and grounding over a scene), AllusFlow (turning hours of video into steps, cycle timing and evidence) and AllusEdge (distilled, quantized deployment on on-site hardware). The company''s site advertises demos and pilots by request; no public API documentation is published.'
image: https://www.allus.ai/assets/allus-logo-navy.svg
layout: provider
modified: '2026-12-09'
name: Allus AI
nav: Providers
network: true
overview: Allus AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Foundation Models, and Manufacturing.
plans:
- name: Allus AI Plans Pricing
  plan_count: 0
  slug: allus-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Allus AI Rate Limits
  slug: allus-ai-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 17.9
      score: 18.1
      weight: 0.15
    base: 9.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Allus AI Domain Security
  slug: allus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allus-ai
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Foundation Models
- Manufacturing
- Industrial AI
- Edge AI
- Video Analytics
website: https://www.allus.ai/
---
