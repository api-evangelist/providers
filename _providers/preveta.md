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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://preveta.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://preveta.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://preveta.com/newsfeed/
- group: operate
  title: ''
  type: Support
  url: https://preveta.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/preveta/security/preveta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preveta-domain-security.yml
- group: other
  href: https://artifacts.apis.io/preveta/privacy/preveta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/preveta-privacy-policy.yml
created: '2026-07-17'
description: Preveta is a healthcare software company that builds an AI-driven care navigation platform and "command center" for specialty clinics. Built on clinical pathways, its software transforms EMR data into actionable insights, giving oncology, urology and gastroenterology practices an entirely new way to view, navigate and manage their patient populations across the cancer care continuum. Preveta is backed by Bullpen Capital and Techstars. As of this profile the company markets a closed clinical SaaS product and does not publish a public API, developer portal, or API documentation.
image: https://preveta.com/wp-content/uploads/2021/10/icon.png
layout: provider
modified: '2026-07-20'
name: Preveta
nav: Providers
network: true
overview: 'Preveta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Urology, and Gastroenterology.


  Preveta''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/preveta/preveta-2026-09-02T151958.png
security:
- kind: domain-security
  name: Preveta Domain Security
  slug: preveta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: preveta
tags:
- Company
- Healthcare
- Oncology
- Urology
- Gastroenterology
- Care Navigation
- Clinical Pathways
- Health IT
- Electronic Health Records
- Patient Population Management
website: https://preveta.com
---
