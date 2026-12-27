---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://exviv.com
  baseurl_source: declared
  description: Free machine-readable catalog and coverage inputs.
  name: EXVIV Discovery API
  slug: exviv-com-discovery-api
- baseURL: https://exviv.com
  baseurl_source: declared
  description: Fixed-price x402 resources. No account or API key required.
  name: EXVIV Paid intel API
  slug: exviv-com-paid-intel-api
- baseURL: https://exviv.com
  baseurl_source: declared
  description: Fixed-price x402 service-directory queries.
  name: EXVIV Paid market data API
  slug: exviv-com-paid-market-data-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/exviv-com/capabilities/exviv-com-capability-edges.yml
  title: EXVIV Business Capability Map
  type: CapabilityMap
  url: capabilities/exviv-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/exviv-com/plans/exviv-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exviv-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/exviv-com/data-model/exviv-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exviv-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/exviv-com/errors/exviv-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exviv-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/exviv-com/llms/exviv-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exviv-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/exviv-com/well-known/exviv-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exviv-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/exviv-com/hosts/exviv-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exviv-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/exviv-com/vendors/exviv-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exviv-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exviv.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exviv.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://exviv.com/guides/competitor-monitoring
- group: auth
  href: https://artifacts.apis.io/exviv-com/security/exviv-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exviv-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exviv.com/
- group: docs
  title: ''
  type: APIReference
  url: https://exviv.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://exviv.com/pricing
created: '2026-11-07'
description: EXVIV tracks competitor pricing, packaging, product, and positioning changes, filters out noise, and attaches the primary source so teams can act with confidence. It provides evidence‑backed market‑change research for product and GTM teams, delivering real‑time competitor intelligence across thousands of companies.
image: https://exviv.com/exviv-share-card.20260805.jpg
layout: provider
modified: '2026-11-07'
name: EXVIV
nav: Providers
network: true
overview: 'EXVIV publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, Paid intel API, and Paid market data API. Tagged areas include Competitor Intelligence, Market Research, Software-as-a-Service, Data Analytics, and Business Intelligence.


  EXVIV''s developer surface includes documentation, API reference, pricing, and 12 more developer resources.'
plans:
- name: EXVIV Plans Pricing
  plan_count: 4
  slug: exviv-com-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 34.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.42
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 52.1
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 34.4
  provenance:
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: EXVIV Domain Security
  slug: exviv-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: exviv-com
tags:
- Competitor Intelligence
- Market Research
- Software-as-a-Service
- Data Analytics
- Business Intelligence
website: https://exviv.com/
---
