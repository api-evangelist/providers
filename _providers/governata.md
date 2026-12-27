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
- group: company
  title: ''
  type: Website
  url: https://governata.com
- group: company
  title: ''
  type: Blog
  url: https://governata.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.governata.com/ar/knowledgehub
- group: auth
  href: https://artifacts.apis.io/governata/security/governata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/governata-domain-security.yml
created: '2026-07-17'
description: Governata is a Saudi Arabia-based data governance and management platform that helps government entities and enterprises turn complex data into business value through comprehensive, PDPL-aligned data management. Its product suite spans Data Governance (business glossary, data catalog, data classification, data lineage, metadata store, data quality), Master Data Management (domains, golden record, matching and survivorship), Data Privacy (personal-data discovery and protection under Saudi Arabia's Personal Data Protection Law, access management, and a service catalog), and Governata Core, an administrative backbone covering license management, audit trail, and workflows. Governata packages role-based solutions for chief data officers, compliance officers, data protection officers, and data stewards, and sector solutions for government, healthcare, financial services, insurance, telecom, retail, energy, and large enterprises. It is backed by 500 Global and is being profiled in
  the API Evangelist network. No public API, developer portal, or machine-readable specification was found at the time of enrichment; this profile captures the company's identity and web presence.
image: https://governata.com/wp-content/uploads/2026/04/GOVERNATA-LOGO-1.svg
layout: provider
modified: '2026-07-19'
name: Governata
nav: Providers
network: true
overview: 'Governata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Governance, Data Management, Master Data Management, and Data Catalog.


  Governata''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/governata/governata-2026-07-25T220137.png
security:
- kind: domain-security
  name: Governata Domain Security
  slug: governata-domain-security
  summary_line: TLSv1.3 · DMARC
slug: governata
tags:
- Company
- Data Governance
- Data Management
- Master Data Management
- Data Catalog
- Privacy
- Metadata
- Data Quality
- Data Lineage
- Compliance
- PDPL
- Saudi Arabia
website: https://governata.com
---
