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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KnowNottingHill Agentic Access
  operation_count: 5
  slug: knownottinghill-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://knownottinghill.com
  baseurl_source: declared
  description: The Agent API from KnowNottingHill — 2 operation(s) for agent.
  name: KnowNottingHill Agent API
  slug: knownottinghill-com-agent-api
- baseURL: https://knownottinghill.com
  baseurl_source: declared
  description: The Places API from KnowNottingHill — 3 operation(s) for places.
  name: KnowNottingHill Places API
  slug: knownottinghill-com-places-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/knownottinghill-com/capabilities/knownottinghill-com-capability-edges.yml
  title: KnowNottingHill Business Capability Map
  type: CapabilityMap
  url: capabilities/knownottinghill-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/knownottinghill-com/agentic-access/knownottinghill-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knownottinghill-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/knownottinghill-com/rules/knownottinghill-com-rules.yml
  title: ''
  type: Spectral
  url: rules/knownottinghill-com-rules.yml
- group: design
  href: https://artifacts.apis.io/knownottinghill-com/json-ld/knownottinghill-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/knownottinghill-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/knownottinghill-com/vocabulary/knownottinghill-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/knownottinghill-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/knownottinghill-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/knownottinghill-com/data-model/knownottinghill-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knownottinghill-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/knownottinghill-com/errors/knownottinghill-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knownottinghill-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knownottinghill-com/conformance/knownottinghill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knownottinghill-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knownottinghill-com/llms/knownottinghill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knownottinghill-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/knownottinghill-com/well-known/knownottinghill-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knownottinghill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/knownottinghill-com/hosts/knownottinghill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knownottinghill-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/knownottinghill-com/vendors/knownottinghill-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knownottinghill-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knownottinghill.com/terms
- group: docs
  title: ''
  type: APIReference
  url: https://knownottinghill.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/knownottinghill-com/security/knownottinghill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knownottinghill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knownottinghill.com/
- group: company
  title: ''
  type: About
  url: https://knownottinghill.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knownottinghill.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://knownottinghill.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://knownottinghill.com/guide
created: '2026-11-13'
description: KnowNottingHill is a curated guide to the Notting Hill neighbourhood in London, offering opinionated picks of cafés, restaurants, pubs, shops and parks. Managed by Andrew, the site updates monthly, verifies information against official venue pages, and excludes sponsored listings. It provides maps, collections and guides for locals and visitors, with a focus on honest, community‑driven recommendations.
image: https://knownottinghill.com/opengraph-image?dc75bd215f6cbe4f
json_schemas:
- name: AgentPlaceSearch
  property_count: 7
  slug: knownottinghill-com-agent-place-search
- name: NearbyPlace
  property_count: 18
  slug: knownottinghill-com-nearby-place
- name: PlacePreview
  property_count: 22
  slug: knownottinghill-com-place-preview
- name: Place
  property_count: 26
  slug: knownottinghill-com-place
jsonld:
- class_count: 7
  name: Knownottinghill Com Context
  property_count: 39
  slug: knownottinghill-com-context
layout: provider
modified: '2026-11-13'
name: KnowNottingHill
nav: Providers
network: true
overview: 'KnowNottingHill publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and Places API. Tagged areas include Community, guide, London, Notting Hill, and Neighborhood.


  The KnowNottingHill catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KnowNottingHill''s developer surface includes API reference, engineering blog, documentation, and 18 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: KnowNottingHill API Rules
  rule_count: 40
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 1
  slug: knownottinghill-com-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 38.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.91
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 24.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/knownottinghill-com/knownottinghill-com-2026-12-08T223148.png
security:
- kind: domain-security
  name: KnowNottingHill Domain Security
  slug: knownottinghill-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: knownottinghill-com-places-skill
  slug: knownottinghill-com-places-skill
  url: https://artifacts.apis.io/knownottinghill-com/skills/knownottinghill-com-places-skill.md
slug: knownottinghill-com
tags:
- Community
- guide
- London
- Notting Hill
- Neighborhood
website: https://knownottinghill.com/
---
