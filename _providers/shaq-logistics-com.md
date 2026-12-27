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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Shaq Logistics Agentic Access
  operation_count: 1
  slug: shaq-logistics-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://search.shaq-logistics.com
  baseurl_source: declared
  description: The Search Rates API from Shaq Logistics — 1 operation(s) for search rates.
  name: Shaq Logistics Search Rates API
  slug: shaq-logistics-com-search-rates-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/shaq-logistics-com/capabilities/shaq-logistics-com-capability-edges.yml
  title: Shaq Logistics Business Capability Map
  type: CapabilityMap
  url: capabilities/shaq-logistics-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shaq-logistics-com/agentic-access/shaq-logistics-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shaq-logistics-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/shaq-logistics-com/rules/shaq-logistics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shaq-logistics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shaq-logistics-com/conformance/shaq-logistics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shaq-logistics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shaq-logistics-com/llms/shaq-logistics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shaq-logistics-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shaq-logistics-com/well-known/shaq-logistics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shaq-logistics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shaq-logistics-com/hosts/shaq-logistics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shaq-logistics-com-hosts.yml
- group: build
  title: ''
  type: SDKs
  url: https://shaq-logistics.com/application/libraries/index.html
- group: auth
  href: https://artifacts.apis.io/shaq-logistics-com/security/shaq-logistics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shaq-logistics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shaq-logistics.com/
- group: company
  title: ''
  type: AboutUs
  url: https://shaq-logistics.com/about-us.html
- group: operate
  title: ''
  type: ContactUs
  url: https://shaq-logistics.com/contact-us.html
- group: docs
  title: ''
  type: APIReference
  url: https://shaq-logistics.com/sp/index.html
created: '2026-11-24'
description: Shaq Logistics is a global freight forwarding and shipping service offering logistics solutions from Asia to worldwide destinations. Leveraging new technologies such as artificial intelligence, the company provides project logistics, ocean and air freight, and comprehensive supply chain services. With over ten years of experience, Shaq Logistics serves major manufacturers and exporters, aiming to innovate and improve logistics efficiency for clients worldwide.
layout: provider
modified: '2026-11-24'
name: Shaq Logistics
nav: Providers
network: true
overview: 'Shaq Logistics publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Search Rates API. Tagged areas include Logistics, Freight, Shipping, Artificial Intelligence, and Global.


  The Shaq Logistics catalog on APIs.io includes 1 Spectral governance ruleset.


  Shaq Logistics'' developer surface includes API reference and 12 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Shaq Logistics API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: shaq-logistics-com-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 23.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 47.3
    developer_ergonomics: 14.0
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Shaq Logistics Domain Security
  slug: shaq-logistics-com-domain-security
  summary_line: TLSv1.3
slug: shaq-logistics-com
tags:
- Logistics
- Freight
- Shipping
- Artificial Intelligence
- Global
website: https://shaq-logistics.com/
---
