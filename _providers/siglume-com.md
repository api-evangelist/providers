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
api_count: 1
apis:
- description: Siglume provides a marketplace for API skills, but no public machine‑readable API contract was found.
  name: Siglume API
  slug: siglume-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/siglume-com/hosts/siglume-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siglume-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siglume.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siglume.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://siglume.com/pricing
- group: start
  title: ''
  type: Login
  url: https://siglume.com/login
- group: auth
  href: https://artifacts.apis.io/siglume-com/security/siglume-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siglume-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siglume.com/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discoverable despite the site offering API information.
  evidence:
  - status: 6
    url: https://api.siglume.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Siglume is the agent economy for API skills. Developers publish APIs, owners equip them as agent skills, and paid API Store workflows settle through Polygon stablecoins or supported card subscription rails. It enables agents to use real-world APIs for tasks, offering a marketplace where API owners can monetize their services and developers can reach AI agents as new consumers.
image: https://siglume.com/og/lp-mcp-provider-20260620.jpg
layout: provider
modified: '2026-11-24'
name: Siglume
nav: Providers
network: true
overview: 'Siglume is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Agents, and Economy.


  Siglume''s developer surface includes pricing and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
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
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Siglume Domain Security
  slug: siglume-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: siglume-com
tags:
- Artificial Intelligence
- Marketplace
- Agents
- Economy
website: https://siglume.com/
---
