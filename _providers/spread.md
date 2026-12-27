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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.spread.ai/resources/stories
- group: company
  title: ''
  type: BlogRSS
  url: https://www.spread.ai/resources/stories/rss.xml
- group: auth
  href: https://artifacts.apis.io/spread/security/spread-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spread-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spread/security/spread-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spread-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spread.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spread.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spread.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spread.ai/
- group: operate
  title: ''
  type: Support
  url: https://solveit.atlassian.net/servicedesk/customer/portal/3
- group: auth
  title: ''
  type: Compliance
  url: https://trust.spread.ai/
- group: agent
  href: https://artifacts.apis.io/spread/llms/spread-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spread-llms.txt
- group: other
  href: https://artifacts.apis.io/spread/compliance/spread-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spread-compliance.yml
created: '2026-07-17'
description: SPREAD is a Berlin-based, AI-native engineering intelligence platform for complex product development and manufacturing. It connects fragmented product lifecycle data across PLM, CAD, ERP, requirements, and simulation systems into a unified engineering ontology, so teams building automotive, defense, and industrial products can find issues earlier and ship faster. The platform surfaces a set of engineering intelligence solutions — Requirements Manager, Product Explorer, Error Inspector, and Action Tower — on top of SPREAD Studio, a low-code environment for building custom analyses, with 40+ connectors to systems such as Teamcenter, Windchill, 3DEXPERIENCE, SAP, Polarion, JIRA, CATIA, and Creo. Customers include Volkswagen, Mercedes-Benz, BMW, Ford, Bosch, Audi, and Daimler Truck. Backed by HV Capital; added to the API Evangelist network and enriched from public sources.
image: https://spread.ai/favicon.ico
layout: provider
modified: '2026-10-06'
name: SPREAD
nav: Providers
network: true
overview: 'SPREAD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Engineering Intelligence, PLM, and Manufacturing.


  SPREAD''s developer surface includes engineering blog, documentation, getting-started guide, support, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 15.1
      score: 8.4
      weight: 0.15
    base: 16.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spread/spread-2026-09-02T160602.png
security:
- kind: domain-security
  name: SPREAD Domain Security
  slug: spread-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SPREAD Trust Center
  slug: spread-trust-center
  summary_line: SOC 2, ISO 27001
slug: spread
tags:
- Company
- Ai Enterprise Software
- Engineering Intelligence
- PLM
- Manufacturing
- Automotive
- Low-Code
- Artificial Intelligence
website: https://spread.ai/
---
