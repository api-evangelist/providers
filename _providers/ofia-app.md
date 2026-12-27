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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ofia-app/llms/ofia-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ofia-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/ofia-app/well-known/ofia-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ofia-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/ofia-app/hosts/ofia-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ofia-app-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://ofia.app/sign-in
- group: auth
  href: https://artifacts.apis.io/ofia-app/security/ofia-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ofia-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ofia.app/
created: '2026-10-30'
description: Ofia provides an AI-powered research document workspace that helps academics, founders, and technical teams organize sources, structure arguments, and draft proposals, reports, and papers with evidence attached. The platform turns messy research material into structured documents, offering automatic LaTeX typesetting and collaborative features.
image: https://ofia.app/opengraph.jpg
layout: provider
modified: '2026-10-30'
name: ofia-app
nav: Providers
network: true
overview: ofia-app is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Collaboration, Document Automation, and Academic Tools.
random_paper: 21
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 18.4
      score: 7.2
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ofia-app/ofia-app-2026-11-03T140501.png
security:
- kind: domain-security
  name: ofia-app Domain Security
  slug: ofia-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ofia-app
tags:
- Artificial Intelligence
- Research
- Collaboration
- Document Automation
- Academic Tools
website: https://ofia.app/
---
