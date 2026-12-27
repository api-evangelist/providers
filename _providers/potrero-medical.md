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
- group: commercial
  href: https://artifacts.apis.io/potrero-medical/plans/potrero-medical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/potrero-medical-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/potrero-medical/llms/potrero-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/potrero-medical-llms.txt
- group: auth
  href: https://artifacts.apis.io/potrero-medical/security/potrero-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/potrero-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://accuryn.com/
- group: company
  title: ''
  type: About
  url: https://accuryn.com/company/
- group: other
  title: ''
  type: Product
  url: https://accuryn.com/product/
- group: company
  title: ''
  type: Blog
  url: https://accuryn.com/knowledgehub/
- group: company
  title: ''
  type: BlogRSS
  url: https://accuryn.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://accuryn.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://accuryn.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/potrero-medical/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@accurynmedical8399/
- group: other
  href: https://artifacts.apis.io/potrero-medical/privacy/potrero-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/potrero-medical-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Potrero Medical (now Accuryn Medical) ships a regulated hardware monitor whose data reaches the EMR through third-party Capsule medical device integration, and its entire web presence is a WordPress marketing site — accuryn.com/openapi.json and every /.well-known/ path return 404, api./docs./developer.accuryn.com do not resolve, and GitHub, npm and PyPI hold no first-party code.
  evidence:
  - status: 404
    url: https://accuryn.com/openapi.json
  - status: 404
    url: https://accuryn.com/.well-known/api-catalog
  - status: 404
    url: https://accuryn.com/.well-known/agent-card.json
  - status: 200
    url: https://potreromed.com/
  - status: 0
    url: https://api.accuryn.com/
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Potrero Medical — which completed a restructuring and now operates as Accuryn Medical — is a Hayward, California predictive-health medical device company founded in 2012. Its FDA-cleared Accuryn Monitoring System turns a Foley catheter into a critical-care sensor, automatically measuring urine output, intra-abdominal pressure and core body temperature so clinicians can detect acute kidney injury, sepsis and abdominal compartment syndrome earlier while reducing CAUTI risk. The monitor reaches the EMR through Capsule medical device integration rather than a first-party developer API: as of August 2026 the company publishes no public API, SDK, developer portal or machine-readable contract of any kind, and its only web surface is a WordPress marketing site at accuryn.com.'
layout: provider
modified: '2026-08-26'
name: Potrero Medical
nav: Providers
network: true
overview: 'Potrero Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Patient Monitoring, and Critical Care.


  Potrero Medical''s developer surface includes engineering blog, support, YouTube channel, and 10 more developer resources.'
plans:
- name: Potrero Medical Plans Pricing
  plan_count: 0
  slug: potrero-medical-plans-pricing
random_paper: 23
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/potrero-medical/potrero-medical-2026-09-02T151831.png
security:
- kind: domain-security
  name: Potrero Medical Domain Security
  slug: potrero-medical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: potrero-medical
tags:
- Company
- Medical Devices
- Healthcare
- Patient Monitoring
- Critical Care
- Medical Device Integration
- Predictive Health
website: https://accuryn.com/
---
