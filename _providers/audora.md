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
- group: other
  href: https://artifacts.apis.io/audora/hosts/audora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audora-hosts.yml
- group: build
  href: https://artifacts.apis.io/audora/integrations/audora-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/audora-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/audora/vendors/audora-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audora-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://audora.art
- group: start
  title: ''
  type: Login
  url: https://app.audora.art/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audora.art/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audora.art/privacy
- group: auth
  href: https://artifacts.apis.io/audora/security/audora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audora-domain-security.yml
created: '2026-12-09'
description: Audora (audora.art) is a Y Combinator-backed audiobook service that turns books and stories into audiobooks performed by a cast designed for each book, giving each character a separate voice. Readers can listen to or read titles in a web app, with the first 30 minutes free, and authors can convert their own books into audiobooks through its author and Studio tools. Support is reachable at support@audora.art.
image: https://audora.art/icon-512.png
layout: provider
modified: '2026-12-09'
name: Audora
nav: Providers
network: true
overview: Audora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audiobooks, Text-to-Speech, Voice, and Publishing.
plans:
- name: Audora Plans Pricing
  plan_count: 0
  slug: audora-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Audora Rate Limits
  slug: audora-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.36
      facet: regulatory
      mean: 17.9
      score: 8.8
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Audora Domain Security
  slug: audora-domain-security
  summary_line: TLSv1.3
slug: audora
tags:
- Company
- Audiobooks
- Text-to-Speech
- Voice
- Publishing
- Consumer
website: https://audora.art
---
