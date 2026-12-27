---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/powerdocs/hosts/powerdocs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/powerdocs-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://powerdocs.so
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/powerdocs-hq
- group: other
  title: ''
  type: X
  url: http://x.com/powerdocs_hq
coverage:
  checked: '2026-12-23'
  detail: powerdocs.so no longer resolves (the .so registry answers NXDOMAIN and lists the domain as inactive), and the last archived homepage from September 2025 sold an end-user RFP copilot with only app login/signup, privacy, terms and changelog links and no API, SDK or developer docs.
  evidence:
  - status: NXDOMAIN
    url: dns:powerdocs.so
  - status: 0
    url: https://powerdocs.so
  - status: 200
    url: https://web.archive.org/web/20250908130753id_/https://powerdocs.so/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Powerdocs is a Berlin-based Y Combinator (W22) company, founded in 2021, building an AI-powered proposal creation platform for businesses, agencies and freelancers: it generates proposals, quotes and requirement documents, and its last archived homepage (September 2025) positioned it as an AI copilot for government RFPs and public tenders. No public API, SDK or developer documentation was found.'
layout: provider
modified: '2026-12-23'
name: Powerdocs
nav: Providers
network: true
overview: Powerdocs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Documents, Software-as-a-Service, AI Assistant, and Proposals.
random_paper: 22
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.78
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: powerdocs
tags:
- Company
- Documents
- Software-as-a-Service
- AI Assistant
- Proposals
- RFP
website: https://powerdocs.so
---
