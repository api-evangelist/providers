---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/beeble/plans/beeble-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beeble-plans-pricing.yml
coverage:
  checked: '2026-11-29'
  detail: The public website is a JavaScript‑rendered SvelteKit app with no discoverable machine‑readable API specification.
  evidence:
  - status: 200
    url: https://beeble.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Beeble provides encrypted email and secure cloud storage solutions, offering a privacy‑focused platform for individuals and businesses. Their services include Beeble Drive for encrypted file storage, secure email communication, and a suite of privacy tools. The company emphasizes zero‑knowledge architecture, ensuring that only users can access their data, and offers flexible plans with unlimited storage options. Beeble aims to simplify secure digital communication while maintaining user control over personal information.
layout: provider
modified: '2026-11-29'
name: Beeble
nav: Providers
network: true
overview: Beeble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Encrypted Email, Cloud Storage, Privacy, and Secure Communication.
plans:
- name: Beeble Plans Pricing
  plan_count: 1
  slug: beeble-plans-pricing
random_paper: 7
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Beeble Domain Security
  slug: beeble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beeble
tags:
- Company
- Encrypted Email
- Cloud Storage
- Privacy
- Secure Communication
---
