---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-11-28'
api_count: 1
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/bipeye/security/bipeye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bipeye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bipeye.com/
created: '2026-10-20'
description: 'BIPEYE is a company surfaced via the API Evangelist harvest backlog (source: g2-catalog) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-20'
name: BIPEYE
nav: Providers
network: true
overview: BIPEYE publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
plans:
- name: BIPEYE Plans Pricing
  plan_count: 4
  slug: bipeye-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: BIPEYE Rate Limits
  slug: bipeye-rate-limits
scopes:
- name: BIPEYE Scopes
  scope_count: 0
  slug: bipeye-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 13.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 27
    catalog_earned: 35.0
    catalog_earned_first_party: 20.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 38.3
    operational_transparency: 19.0
  previous_composite: 13.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bipeye/bipeye-2026-11-03T121738.png
security:
- kind: authentication
  name: BIPEYE Authentication
  slug: bipeye-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BIPEYE Domain Security
  slug: bipeye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: embed-link
  slug: bipeye-embed-link
slug: bipeye
tags:
- Company
website: https://bipeye.com/
---
