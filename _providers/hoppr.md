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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: HOPPR provides AI services for medical imaging, offering a secure environment for model development and validation.
  name: HOPPR API
  slug: hoppr-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hoppr/well-known/hoppr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hoppr-well-known.yml
- group: other
  href: https://artifacts.apis.io/hoppr/hosts/hoppr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hoppr-hosts.yml
- group: other
  href: https://artifacts.apis.io/hoppr/vendors/hoppr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hoppr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hoppr/security/hoppr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoppr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-04'
  detail: The provider's website does not expose any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 404
    url: https://www.hoppr.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: 'HOPPR is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-03'
name: HOPPR
nav: Providers
network: true
overview: HOPPR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 21
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hoppr/hoppr-2026-12-08T215039.png
security:
- kind: domain-security
  name: HOPPR Domain Security
  slug: hoppr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hoppr
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
