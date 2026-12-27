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
- group: company
  title: ''
  type: Blog
  url: https://www.ndata.cz/blog
- group: company
  title: ''
  type: Website
  url: https://www.ndata.cz/
- group: operate
  title: ''
  type: Support
  url: https://www.ndata.cz/en/contact
- group: auth
  href: https://artifacts.apis.io/ndata/security/ndata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ndata-domain-security.yml
created: '2026-07-17'
description: 'nData (ndata.cz) is a European pharmaceutical software company operating since 2005 that builds GxP-compliant, AI-assisted systems for the pharma lifecycle: portfolio and project management (ePM), regulatory affairs (eRA), quality control planning (eQCP), artwork and packaging management (eAW), controlled documentation (eDOCS), clinical trial documentation / eTMF, plus eLAB (R&D lab operations), and eGO and eTRANSFER (launching Q3/2026). Its public web presence is a marketing and product-catalog site; nData publishes no public API, SDK, developer portal, or machine-readable specifications. Note: this repo was seeded as a bain-capital-ventures ai-infrastructure portfolio stub, but the ndata.cz surface is a pharmaceutical GxP software vendor — the portfolio match appears to be a mismatch.'
image: https://www.ndata.cz/images/brand/ndata-logo-dark.png
layout: provider
modified: '2026-10-06'
name: Ndata
nav: Providers
network: true
overview: 'Ndata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Regulatory Affairs, Quality Management, and Compliance.


  Ndata''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 4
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
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ndata/ndata-2026-08-07T184754.png
security:
- kind: domain-security
  name: Ndata Domain Security
  slug: ndata-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: ndata
tags:
- Company
- Pharmaceuticals
- Regulatory Affairs
- Quality Management
- Compliance
- Clinical Trials
- Life Sciences
- GxP
- Software
website: https://www.ndata.cz/
---
