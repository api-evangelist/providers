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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/watchtower-lat/llms/watchtower-lat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/watchtower-lat-llms.txt
- group: agent
  href: https://artifacts.apis.io/watchtower-lat/well-known/watchtower-lat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/watchtower-lat-well-known.yml
- group: other
  href: https://artifacts.apis.io/watchtower-lat/hosts/watchtower-lat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/watchtower-lat-hosts.yml
- group: auth
  href: https://artifacts.apis.io/watchtower-lat/security/watchtower-lat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/watchtower-lat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://watchtower.lat/
- group: docs
  title: ''
  type: Documentation
  url: https://watchtower.lat/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://watchtower.lat/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://watchtower.lat/terms
coverage:
  checked: '2026-11-28'
  detail: Documentation is available at https://watchtower.lat/docs but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://watchtower.lat/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Watchtower provides a free tech job monitoring service for AI agents. It aggregates job postings from various tech company career boards and offers a persistent watch capability where agents can define criteria such as role, location, and salary. The service returns structured JSON updates only for new matching postings, enabling efficient, automated job tracking without repeated scraping. It operates without requiring user accounts for basic usage and emphasizes privacy, storing minimal metadata.
layout: provider
modified: '2026-11-28'
name: Watchtower
nav: Providers
network: true
overview: 'Watchtower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job Monitoring, Artificial Intelligence, and Tech Jobs.


  Watchtower''s developer surface includes documentation and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 9.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Watchtower Domain Security
  slug: watchtower-lat-domain-security
  summary_line: TLSv1.3
slug: watchtower-lat
tags:
- Company
- Job Monitoring
- Artificial Intelligence
- Tech Jobs
website: https://watchtower.lat/
---
