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
  href: https://artifacts.apis.io/jet-hospitality/llms/jet-hospitality-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jet-hospitality-llms.txt
- group: agent
  href: https://artifacts.apis.io/jet-hospitality/well-known/jet-hospitality-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jet-hospitality-well-known.yml
- group: other
  href: https://artifacts.apis.io/jet-hospitality/hosts/jet-hospitality-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jet-hospitality-hosts.yml
- group: other
  href: https://artifacts.apis.io/jet-hospitality/vendors/jet-hospitality-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jet-hospitality-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://jethospitality.com/category/press/
- group: company
  title: ''
  type: Blog
  url: https://jethospitality.com/blog/
- group: auth
  href: https://artifacts.apis.io/jet-hospitality/security/jet-hospitality-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jet-hospitality-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jethospitality.com/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.jethospitality.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Jet Hospitality operates a portfolio of lifestyle lodging properties across the western United States, offering boutique hotels, cabins, glamping tents, tiny homes, and RV sites. The company curates historic inns and motor courts into modern basecamps, providing amenities such as hot showers, fire pits, and communal spaces for travelers, retreats, and events. It emphasizes a personal, hands‑on hospitality experience with a focus on outdoor adventure and community gathering.
image: https://jethospitality.b-cdn.net/wp-content/uploads/2024/12/JET-SHARING-THUMBNAIL-FOR-WEBSITE.png
layout: provider
modified: '2026-12-04'
name: Jet Hospitality
nav: Providers
network: true
overview: 'Jet Hospitality is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Lodging, Travel, Outdoor, and Boutique.


  Jet Hospitality''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jet-hospitality/jet-hospitality-2026-12-08T221724.png
security:
- kind: domain-security
  name: Jet Hospitality Domain Security
  slug: jet-hospitality-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jet-hospitality
tags:
- Hospitality
- Lodging
- Travel
- Outdoor
- Boutique
website: https://jethospitality.com/
---
