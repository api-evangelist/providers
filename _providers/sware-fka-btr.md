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
  href: https://artifacts.apis.io/sware-fka-btr/security/sware-fka-btr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sware-fka-btr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sware.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sware.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.sware.com/contact
- group: auth
  title: SOC 2 and ISO 9001 certifications
  type: Compliance
  url: https://www.sware.com/
- group: design
  href: https://artifacts.apis.io/sware-fka-btr/conformance/sware-fka-btr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sware-fka-btr-conformance.yml
created: '2026-07-17'
description: Sware (formerly BTR) is a life sciences software company providing AI-driven GxP validation for regulated life sciences and pharmaceutical organizations. Its Res_Q SaaS platform combines a decade of validation intelligence with a Data Cloud and AI agents that automate validation work, surface insights, and keep every decision explainable, traceable, and reversible. A companion product, GxPNext, delivers agentic validation built for software development so teams can embed GxP validation directly into their applications, ship faster, and simplify customer audits. Sware serves quality, regulatory, and engineering leaders across software validation, AI/ML validation, plant and equipment validation, and medical device / SaMD development, and publishes SOC 2 and ISO 9001 certifications. It is backed by Insight Partners. No public API, developer portal, or OpenAPI is available today (the Res_Q API page is password-gated), so this profile captures the company's public identity, compliance
  posture, and domain-security probe.
image: https://www.sware.com/hubfs/Website/_Global%20Assets/Featured%20Images/SWR_Homepage_Feat-IMG_1500x750.png
layout: provider
modified: '2026-07-21'
name: Sware (fka BTR)
nav: Providers
network: true
overview: 'Sware (fka BTR) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Validation, and GxP.


  Sware (fka BTR)''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 9.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sware-fka-btr/sware-fka-btr-2026-09-02T161340.png
security:
- kind: domain-security
  name: Sware (fka BTR) Domain Security
  slug: sware-fka-btr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sware-fka-btr
tags:
- Company
- Healthcare
- Life Sciences
- Validation
- GxP
- Compliance
- Quality Assurance
- Regulatory
- Pharmaceuticals
- Artificial Intelligence
website: https://www.sware.com/
---
