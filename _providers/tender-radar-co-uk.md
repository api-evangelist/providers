---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tender Radar Agentic Access
  operation_count: 6
  slug: tender-radar-co-uk-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://tender-radar.co.uk/api/v1
  baseurl_source: declared
  description: The Buyers API from Tender Radar — 1 operation(s) for buyers.
  name: Tender Radar Buyers API
  slug: tender-radar-co-uk-buyers-api
- baseURL: https://tender-radar.co.uk/api/v1
  baseurl_source: declared
  description: The Contracts API from Tender Radar — 1 operation(s) for contracts.
  name: Tender Radar Contracts API
  slug: tender-radar-co-uk-contracts-api
- baseURL: https://tender-radar.co.uk/api/v1
  baseurl_source: declared
  description: The Matches API from Tender Radar — 1 operation(s) for matches.
  name: Tender Radar Matches API
  slug: tender-radar-co-uk-matches-api
- baseURL: https://tender-radar.co.uk/api/v1
  baseurl_source: declared
  description: The Renewals API from Tender Radar — 1 operation(s) for renewals.
  name: Tender Radar Renewals API
  slug: tender-radar-co-uk-renewals-api
- baseURL: https://tender-radar.co.uk/api/v1
  baseurl_source: declared
  description: The Suppliers API from Tender Radar — 1 operation(s) for suppliers.
  name: Tender Radar Suppliers API
  slug: tender-radar-co-uk-suppliers-api
- baseURL: https://tender-radar.co.uk/api/v1
  baseurl_source: declared
  description: The Tenders API from Tender Radar — 1 operation(s) for tenders.
  name: Tender Radar Tenders API
  slug: tender-radar-co-uk-tenders-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/tender-radar-co-uk/capabilities/tender-radar-co-uk-capability-edges.yml
  title: Tender Radar Business Capability Map
  type: CapabilityMap
  url: capabilities/tender-radar-co-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tender-radar-co-uk/agentic-access/tender-radar-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tender-radar-co-uk-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tender-radar-co-uk/plans/tender-radar-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tender-radar-co-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tender-radar-co-uk/rules/tender-radar-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/tender-radar-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/tender-radar-co-uk/json-ld/tender-radar-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tender-radar-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/tender-radar-co-uk/vocabulary/tender-radar-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tender-radar-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tender-radar-co-uk/data-model/tender-radar-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tender-radar-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/tender-radar-co-uk/errors/tender-radar-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tender-radar-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tender-radar-co-uk/conformance/tender-radar-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tender-radar-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tender-radar-co-uk/llms/tender-radar-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tender-radar-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/tender-radar-co-uk/well-known/tender-radar-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tender-radar-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/tender-radar-co-uk/hosts/tender-radar-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tender-radar-co-uk-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://tender-radar.co.uk/status
- group: auth
  title: ''
  type: Security
  url: https://tender-radar.co.uk/tenders/security
- group: start
  title: ''
  type: Login
  url: https://tender-radar.co.uk/login
- group: auth
  href: https://artifacts.apis.io/tender-radar-co-uk/authentication/tender-radar-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tender-radar-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tender-radar-co-uk/security/tender-radar-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tender-radar-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tender-radar.co.uk
- group: docs
  title: ''
  type: Documentation
  url: https://tender-radar.co.uk/developers
- group: docs
  title: ''
  type: APIReference
  url: https://tender-radar.co.uk/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://tender-radar.co.uk/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tender-radar.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tender-radar.co.uk/privacy
created: '2026-11-20'
description: Tender Radar provides a daily service that aggregates and curates public sector tender opportunities across the United Kingdom. By scanning official procurement portals, it offers businesses a searchable database of open tenders, funding competitions, and framework agreements. Users can create free accounts to receive tailored tender matches, set up alerts, and export data for integration with CRM systems. The platform also supplies guides, research reports, and compliance assistance to help suppliers navigate the public procurement process effectively.
image: https://tender-radar.co.uk/opengraph-image?ca5a954b961fd040
jsonld:
- class_count: 4
  name: Tender Radar Co Uk Context
  property_count: 25
  slug: tender-radar-co-uk-context
layout: provider
modified: '2026-11-20'
name: Tender Radar
nav: Providers
network: true
overview: 'Tender Radar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Buyers API, Contracts API, Matches API, and 3 more. Tagged areas include Company, Public Sector, Procurement, Data Aggregation, and United Kingdom.


  The Tender Radar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tender Radar''s developer surface includes authentication, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: Tender Radar Plans Pricing
  plan_count: 5
  slug: tender-radar-co-uk-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Tender Radar API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: tender-radar-co-uk-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    base: 46.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.11
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Tender Radar Authentication
  slug: tender-radar-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tender Radar Domain Security
  slug: tender-radar-co-uk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tender-radar-co-uk
tags:
- Company
- Public Sector
- Procurement
- Data Aggregation
- United Kingdom
website: https://tender-radar.co.uk
---
