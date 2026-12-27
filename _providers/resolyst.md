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
  type: Website
  url: https://www.resolyst.com
- group: start
  title: ''
  type: SignUp
  url: https://www.resolyst.com/sign-in
- group: auth
  href: https://artifacts.apis.io/resolyst/security/resolyst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resolyst-domain-security.yml
created: '2026-07-17'
description: Resolyst is a specialty-care platform that positions itself as the intelligence layer for AI-enabled specialty care, extending the reach of the world's leading clinicians with continuous, research-first expertise. Rather than episodic consultations, Resolyst provides ongoing multidisciplinary medical oversight for patients with chronic conditions through specialist nurses, pharmacists, dieticians, physiotherapists and psychologists, connecting patients with local and international experts, embedding clinical research into care pathways, and convening condition-specific international expert panels for second opinions and clinical pathway oversight. Backed by Seedcamp, it is tracked in the API Evangelist network as a company profile; no public API, developer portal, or technical documentation surface is currently published.
image: https://resolyst.com/resolyst_og.png
layout: provider
modified: '2026-07-20'
name: Resolyst
nav: Providers
network: true
overview: 'Resolyst is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Specialty Care, Chronic Conditions, and Digital Health.


  Resolyst''s developer surface includes signup flow and 2 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.38
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.4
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
screenshot: https://apis.io/screenshots/resolyst/resolyst-2026-09-02T153542.png
security:
- kind: domain-security
  name: Resolyst Domain Security
  slug: resolyst-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resolyst
tags:
- Company
- Healthcare
- Specialty Care
- Chronic Conditions
- Digital Health
- Clinical Research
- Artificial Intelligence
- Telehealth
website: https://www.resolyst.com
---
