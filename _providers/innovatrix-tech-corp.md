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
- group: auth
  href: https://artifacts.apis.io/innovatrix-tech-corp/security/innovatrix-tech-corp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innovatrix-tech-corp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsahl.io
- group: company
  title: ''
  type: Blog
  url: https://getsahl.io/blogs/
- group: operate
  title: ''
  type: Support
  url: https://getsahl.io/contact/
- group: start
  title: ''
  type: Login
  url: https://app.getsahl.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getsahl/
created: '2026-07-17'
description: Innovatrix Tech, Corp. operates Sahl (getsahl.io), an AI-powered Governance, Risk, and Compliance (GRC) platform built in the MENA region for MENA organizations. Sahl automates policy generation, control mapping, risk assessment, evidence tracking, vulnerability scanning, and audit preparation across 20+ regulatory frameworks including PDPL, ISO 27001, SOC 2, GDPR, NCA ECC, and SAMA CSF, aiming to reduce compliance work from months to weeks with an AI DPO assistant and compliance copilot. The company was part of the Sanabil Investments x 500 Global Accelerator (Batch 8). It surfaced in the API Evangelist network as a 500 Global portfolio company; as of this pass it publishes a marketing site and a customer application login but no public API, developer portal, or SDKs.
image: https://getsahl.io/wp-content/uploads/2025/03/Sahl_logo.png
layout: provider
modified: '2026-07-19'
name: Sahl
nav: Providers
network: true
overview: 'Sahl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GRC, Compliance, Governance, and Risk Management.


  Sahl''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innovatrix-tech-corp/innovatrix-tech-corp-2026-07-25T222501.png
security:
- kind: domain-security
  name: Sahl Domain Security
  slug: innovatrix-tech-corp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: innovatrix-tech-corp
tags:
- Company
- GRC
- Compliance
- Governance
- Risk Management
- Security
- Regulatory
- Audit
- MENA
- Artificial Intelligence
website: https://getsahl.io
---
