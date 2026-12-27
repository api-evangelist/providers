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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Yasha Hotel Agentic Access
  operation_count: 2
  slug: yashahotel-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://yashahotel.com
  baseurl_source: declared
  description: The Availability API from Yasha Hotel — 1 operation(s) for availability.
  name: Yasha Hotel Availability API
  slug: yashahotel-com-availability-api
- baseURL: https://yashahotel.com
  baseurl_source: declared
  description: The Rooms API from Yasha Hotel — 1 operation(s) for rooms.
  name: Yasha Hotel Rooms API
  slug: yashahotel-com-rooms-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/yashahotel-com/capabilities/yashahotel-com-capability-edges.yml
  title: Yasha Hotel Business Capability Map
  type: CapabilityMap
  url: capabilities/yashahotel-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/yashahotel-com/vocabulary/yashahotel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yashahotel-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yashahotel-com/data-model/yashahotel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yashahotel-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/yashahotel-com/agentic-access/yashahotel-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yashahotel-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yashahotel-com/rules/yashahotel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/yashahotel-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/yashahotel-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yashahotel-com/errors/yashahotel-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yashahotel-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yashahotel-com/conformance/yashahotel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yashahotel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yashahotel-com/llms/yashahotel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yashahotel-com-llms.txt
- group: other
  href: https://artifacts.apis.io/yashahotel-com/hosts/yashahotel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yashahotel-com-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://yashahotel.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/yashahotel-com/security/yashahotel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yashahotel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yashahotel.com/
created: '2026-11-28'
description: Yasha Hotel is a 3‑star family hotel located at 27 Rue Joseph Junck, Luxembourg‑Gare, offering 28 rooms, a buffet breakfast, free Wi‑Fi, and 24‑hour reception. The hotel provides direct booking with a 10 % discount, secure Stripe pre‑authorisation, and group event facilities. It serves business and leisure travellers with easy access to Luxembourg central station and nearby attractions.
image: https://yashahotel.com/assets/photos/194044038.webp
json_schemas:
- name: AvailabilityRequest
  property_count: 0
  slug: yashahotel-com-availability-request
- name: RoomAvailability
  property_count: 0
  slug: yashahotel-com-room-availability
- name: Room
  property_count: 0
  slug: yashahotel-com-room
layout: provider
modified: '2026-11-28'
name: Yasha Hotel
nav: Providers
network: true
overview: 'Yasha Hotel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Availability API and Rooms API. Tagged areas include Hotels, Hospitality, Luxembourg, Travel, and Accommodation.


  The Yasha Hotel catalog on APIs.io includes 1 Spectral governance ruleset.


  Yasha Hotel''s developer surface includes API reference and 12 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Yasha Hotel API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: yashahotel-com-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 8.7
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Yasha Hotel Domain Security
  slug: yashahotel-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: yashahotel-com-check-room-availability
  slug: yashahotel-com-check-room-availability
  url: https://artifacts.apis.io/yashahotel-com/skills/yashahotel-com-check-room-availability.md
slug: yashahotel-com
tags:
- Hotels
- Hospitality
- Luxembourg
- Travel
- Accommodation
website: https://yashahotel.com/
---
