---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Requires approval
  onboarding: approval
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
api_count: 3
apis:
- description: Partner/OEM-gated cloud AI surface behind Second Opinion. When an imaging partner uploads a bitewing, periapical, panoramic, or CBCT radiograph, Pearl's cloud computer-vision service analyzes it and r
  name: Pearl Second Opinion Image Analysis API
  provenance: modeled
  slug: pearl-dental-second-opinion-image-analysis-api
- description: Practice Intelligence pairs Pearl's diagnostic AI with full practice-management-system data to surface clinical quality, financial performance, appointment compliance, case acceptance, and per-provide
  name: Pearl Practice Intelligence Analytics API
  provenance: modeled
  slug: pearl-dental-practice-intelligence-analytics-api
- description: 'The integration/enablement layer through which Pearl is provisioned inside third-party imaging and practice management systems - including as an authorized vendor in the Henry Schein One API Exchange '
  name: Pearl PMS Integration Exchange API
  provenance: modeled
  slug: pearl-dental-pms-integration-exchange-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/pearl-dental/security/pearl-dental-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pearl-dental-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hellopearl
- group: company
  title: ''
  type: Website
  url: https://hellopearl.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.hellopearl.com
- group: build
  title: ''
  type: Integrations
  url: https://www.hellopearl.com/native-integration
- group: start
  title: ''
  type: Portal
  url: https://management.hellopearl.com/
- group: commercial
  href: https://artifacts.apis.io/pearl-dental/plans/pearl-dental-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pearl-dental-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://hellopearl.com/blog
created: '2026-07-05'
description: Pearl is a dental AI computer-vision company whose FDA-cleared products - Second Opinion (real-time pathology and restorative detection on 2D and 3D dental radiographs), Practice Intelligence (clinical and operational analytics over full practice-management-system data), and Precheck (AI insurance claim review) - are delivered by embedding Pearl's cloud AI into third-party imaging and practice management software rather than through a public, self-serve developer API. Pearl integrates natively with 40+ imaging/PMS platforms (DEXIS, Carestream, Planmeca Romexis, Dentsply Sirona Sidexis, Apteryx XVWeb, MiPACS, Open Dental, Dentrix, Eaglesoft, Curve, Denticon, Software of Excellence EXACT) and is an authorized vendor in the Henry Schein One API Exchange. There is no publicly documented, self-signup Pearl developer API, SDK, or OpenAPI reference; API access is partner/OEM-gated and arranged through Pearl's integrations and sales teams. The API surfaces below are modeled from Pearl's
  public product descriptions and integration architecture, not from published Pearl API reference documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pearl-dental.png
layout: provider
modified: '2026-07-05'
name: Pearl
nav: Providers
network: true
overview: 'Pearl is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Dental, Computer Vision, Radiology, and Medical Imaging.


  Pearl''s developer surface includes documentation, developer portal, engineering blog, and 5 more developer resources.'
plans:
- name: Pearl Plans Pricing
  plan_count: 0
  slug: pearl-dental-plans-pricing
random_paper: 9
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 11.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pearl-dental/pearl-dental-2026-08-07T191728.png
security:
- kind: domain-security
  name: Pearl Domain Security
  slug: pearl-dental-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pearl-dental
tags:
- Artificial Intelligence
- Dental
- Computer Vision
- Radiology
- Medical Imaging
- Pathology Detection
- Healthcare
website: https://hellopearl.com
---
