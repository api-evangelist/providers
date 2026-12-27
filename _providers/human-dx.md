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
  url: https://www.humandx.org/blog/
- group: auth
  href: https://artifacts.apis.io/human-dx/security/human-dx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/human-dx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humandx.org
created: '2026-07-17'
description: The Human Diagnosis Project (Human Dx) is a nonprofit initiative building an open, global medical intelligence system that combines the collective insight of physicians with machine learning to help make high-quality, affordable healthcare accessible to everyone. Its programs pair clinical microlearning and training tools for medical trainees with a specialist eConsult network that connects safety-net and underserved patients and their primary-care providers to volunteer specialists. The organization operates under the tagline "Rise together." Surfaced in the API Evangelist network as a portfolio-lead stub; no public API, developer portal, or machine-readable API surface was found during enrichment.
image: https://resources.humandx.org/static/img/symbol_v3_og_image.jpg
layout: provider
modified: '2026-10-06'
name: Human DX
nav: Providers
network: true
overview: 'Human DX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Medical, and Diagnosis.


  Human DX''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.72
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/human-dx/human-dx-2026-07-25T221647.png
security:
- kind: domain-security
  name: Human DX Domain Security
  slug: human-dx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: human-dx
tags:
- Company
- Health
- Healthcare
- Medical
- Diagnosis
- Machine Learning
- Non-Profit
- Clinical Decision Support
website: https://humandx.org
---
