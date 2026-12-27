---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/venova-medical/plans/venova-medical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/venova-medical-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/venova-medical/rate-limits/venova-medical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/venova-medical-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://venovamedical.com/
- group: company
  title: ''
  type: Blog
  url: https://venovamedical.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://venovamedical.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/venova-medical-inc
- group: start
  title: ''
  type: ClinicalTrial
  url: https://clinicaltrials.gov/study/NCT05757726
- group: agent
  href: https://artifacts.apis.io/venova-medical/llms/venova-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venova-medical-llms.txt
- group: auth
  href: https://artifacts.apis.io/venova-medical/security/venova-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venova-medical-domain-security.yml
coverage:
  checked: '2026-09-02'
  detail: Venova Medical is a clinical-stage manufacturer of a percutaneous AV fistula device; its entire web presence is a four-page WordPress/Divi marketing site with no developer, docs or API section, and every contract-discovery path probed on venovamedical.com returned the site's 404 template.
  evidence:
  - status: 404
    url: https://venovamedical.com/openapi.json
  - status: 404
    url: https://venovamedical.com/.well-known/api-catalog
  - status: 404
    url: https://venovamedical.com/.well-known/agent-card.json
  - status: 404
    url: https://venovamedical.com/.well-known/security.txt
  - status: 200
    url: https://venovamedical.com/page-sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-09-02'
description: 'Venova Medical, Inc. is a privately held, clinical-stage medical device company in Los Gatos, California, developing minimally invasive vascular access technology for patients on hemodialysis. Its Velocity Percutaneous AVF System is a next-generation percutaneous arteriovenous fistula (pAVF) device intended to create a functional dialysis access with fewer reinterventions and faster maturation than a surgically created fistula, targeting the stenosis at the artery-vein junction that is the most common barrier to AVF success. The company is running the VENOS clinical program (VENOS-2 early feasibility, VENOS-3 IDE pivotal) toward FDA approval; the Velocity System remains investigational and is not FDA cleared or approved. Venova is backed by ShangBay Capital, Banyan Pacific, Aphelion Capital, Cardeation, Kofa Healthcare, Catalyst Health Ventures, Cadence Growth Capital and Mirae Asset Capital Life Science. Venova publishes no public API, developer portal, SDK or machine-readable
  specification: it is a physical medical device manufacturer, not a software provider.'
image: https://venovamedical.com/wp-content/uploads/2023/02/Venova-Logo.png
layout: provider
modified: '2026-09-02'
name: Venova Medical
nav: Providers
network: true
overview: 'Venova Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Hemodialysis, and Vascular Access.


  Venova Medical''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Venova Medical Plans Pricing
  plan_count: 0
  slug: venova-medical-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Venova Medical Rate Limits
  slug: venova-medical-rate-limits
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.47
  coverage:
    artifact_dirs: 9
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
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/venova-medical/venova-medical-2026-10-11T132826.png
security:
- kind: domain-security
  name: Venova Medical Domain Security
  slug: venova-medical-domain-security
  summary_line: TLSv1.3
slug: venova-medical
tags:
- Company
- Medical Devices
- Healthcare
- Hemodialysis
- Vascular Access
- Nephrology
- Interventional Cardiology
- Clinical Stage
- Life Sciences
website: https://venovamedical.com/
---
