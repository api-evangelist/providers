---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for Famelab offering AI‑driven sales agent integrations.
  name: Famelab API
  slug: famelab-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/famelab-io/well-known/famelab-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/famelab-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/famelab-io/hosts/famelab-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/famelab-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/famelab-io/vendors/famelab-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/famelab-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.famelab.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.famelab.io/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.famelab.io/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.famelab.io
- group: company
  title: ''
  type: Blog
  url: https://www.famelab.io/blog
- group: auth
  href: https://artifacts.apis.io/famelab-io/security/famelab-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/famelab-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://famelab.io/
coverage:
  checked: '2026-11-07'
  detail: Developer portal requires login to access API documentation and base URL.
  evidence:
  - status: 200
    url: https://portal.famelab.io
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Famelab provides AI‑driven sales agents that operate on LinkedIn on behalf of B2B founders, agencies and sales teams. Their platform automates prospecting, outreach, follow‑up and meeting scheduling while keeping human control over messaging. The service offers white‑label solutions, customizable agents, and integrates with LinkedIn limits, aiming to boost lead generation and conversion for customers.
layout: provider
modified: '2026-11-07'
name: Famelab
nav: Providers
network: true
overview: 'Famelab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include LinkedIn, B2B, Outreach automation, Appointment Scheduling, and White Label.


  Famelab''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Famelab Domain Security
  slug: famelab-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: famelab-io
tags:
- LinkedIn
- B2B
- Outreach automation
- Appointment Scheduling
- White Label
- AI Agents
website: https://famelab.io/
---
