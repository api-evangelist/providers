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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/harper/llms/harper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harper-llms.txt
- group: other
  href: https://artifacts.apis.io/harper/hosts/harper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harper-hosts.yml
- group: build
  href: https://artifacts.apis.io/harper/integrations/harper-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/harper-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/harper/vendors/harper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harper-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.harperinsure.com
- group: company
  title: ''
  type: Blog
  url: https://www.harperinsure.com/news
- group: company
  title: Engineering Blog
  type: Blog
  url: https://www.harperinsure.com/engineering
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harperinsure.com/privacypolicy
- group: start
  title: Customer Portal
  type: Login
  url: https://link.harperinsure.com/
- group: auth
  href: https://artifacts.apis.io/harper/security/harper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harper-domain-security.yml
- group: other
  href: https://artifacts.apis.io/harper/privacy/harper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harper-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.harperinsure.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Harper is an AI-native commercial insurance brokerage founded in 2024 and headquartered in San Francisco. Harper pairs licensed insurance experts with a proprietary AI tech stack that automates core brokerage workflows — reading applications, routing submissions, following up with underwriters, and managing client communications — to place excess & surplus (E&S) and specialty commercial coverage across industries from trucking and construction to technology, CPG, and professional services. Businesses can get bound coverage in 24-48 hours rather than weeks. The company is backed by Emergence Capital and Y Combinator and raised a $47M Series A and seed round in early 2026. Harper does not currently publish a public developer API; this profile tracks the company's identity and public web surface for the API Evangelist network.
image: https://www.harperinsure.com/favicon.svg
layout: provider
modified: '2026-07-19'
name: Harper
nav: Providers
network: true
overview: 'Harper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance Tech, Insurance, Insurtech, and Commercial Insurance.


  Harper''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 16.6
      score: 4.3
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.83
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harper/harper-2026-07-25T220738.png
security:
- kind: domain-security
  name: Harper Domain Security
  slug: harper-domain-security
  summary_line: TLSv1.3 · DMARC
slug: harper
tags:
- Company
- Insurance Tech
- Insurance
- Insurtech
- Commercial Insurance
- Insurance Brokerage
- Business Insurance
- Artificial Intelligence
website: https://www.harperinsure.com
---
