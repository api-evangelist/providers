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
  type: BlogRSS
  url: https://www.modeln.com/feed/
- group: auth
  href: https://artifacts.apis.io/model-n/security/model-n-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/model-n-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.modeln.com/
- group: auth
  href: https://artifacts.apis.io/model-n/security/model-n-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/model-n-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.modeln.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.modeln.com/Knowledge_Center
- group: company
  title: ''
  type: Website
  url: http://www.modeln.com
created: '2026-07-17'
description: Model N is a revenue management software company that has served the pharmaceutical and medtech industries for more than 25 years. Its cloud commercial platform helps life sciences innovators grow market access, optimize revenue, and maintain regulatory compliance across provider and payer management, US Government Pricing and Medicaid, global pricing and tender management, 340B vigilance, state price transparency, deal management, and its Intelligence Cloud and Data nSights analytics. Model N is enterprise SaaS with a customer support portal and knowledge center but no public developer API surface; this profile captures the company identity plus its published security, trust, and compliance posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/model-n.png
layout: provider
modified: '2026-10-06'
name: Model N
nav: Providers
network: true
overview: 'Model N is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Pharmaceuticals, and Medical Technology.


  Model N''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.93
  coverage:
    artifact_dirs: 5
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
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/model-n/model-n-2026-08-07T183928.png
security:
- kind: domain-security
  name: Model N Domain Security
  slug: model-n-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Model N Trust Center
  slug: model-n-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO/IEC 27001:2022, CSA STAR Level 1, CSA STAR Level 2, EU-US Data Privacy Framework, UK Extension to EU-US DPF, Swiss-US DPF, TRUSTe, GDPR (Standard Contractual Clauses)
slug: model-n
tags:
- Company
- Healthcare
- Life Sciences
- Pharmaceuticals
- Medical Technology
- Revenue Management
- Government Pricing
- Compliance
website: http://www.modeln.com
---
