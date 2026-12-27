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
- group: agent
  href: https://artifacts.apis.io/eos-data-analytics/llms/eos-data-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eos-data-analytics-llms.txt
- group: other
  href: https://artifacts.apis.io/eos-data-analytics/hosts/eos-data-analytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eos-data-analytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/eos-data-analytics/vendors/eos-data-analytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eos-data-analytics-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://eos.com/industries/security/
- group: company
  title: ''
  type: Newsroom
  url: https://eos.com/company/newsroom/
- group: start
  title: ''
  type: Login
  url: https://crop-monitoring.eos.com/login
- group: auth
  href: https://artifacts.apis.io/eos-data-analytics/security/eos-data-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eos-data-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eos.com/
- group: company
  title: ''
  type: Blog
  url: https://eos.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eos.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eos.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.eos.com/
- group: docs
  title: ''
  type: APIReference
  url: https://doc.eos.com/docs/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://eos.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/eos-data-analytics/terms/eos-data-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eos-data-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eos-data-analytics/privacy/eos-data-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eos-data-analytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eos-data-analytics/eligibility/eos-data-analytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eos-data-analytics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eos-data-analytics/data-license/eos-data-analytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eos-data-analytics-data-license.yml
coverage:
  checked: 2026-09-23
  detail: Documentation at https://doc.eos.com/ is rendered via Docusaurus and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://doc.eos.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-23'
description: EOS Data Analytics (EOSDA) provides satellite imagery and analytics platforms for agriculture, forestry, infrastructure, and environmental monitoring. Their solutions include LandViewer for visualizing satellite data, Crop Monitoring for precision agriculture, and EOS RayVision for advanced visualisation. The company offers a Satellite Data API that gives programmatic access to high‑resolution imagery, analytics, and AI‑driven insights, serving sectors such as finance, insurance, and disaster response.
image: https://eos.com/wp-content/uploads/2022/12/Fb-1080x1080-min.png
layout: provider
modified: '2026-09-23'
name: EOS Data Analytics
nav: Providers
network: true
overview: 'EOS Data Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Satellite, Analytics, Agriculture, and Environmental.


  EOS Data Analytics'' developer surface includes engineering blog, documentation, API reference, support, and 14 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 20.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eos-data-analytics/eos-data-analytics-2026-10-11T104231.png
security:
- kind: domain-security
  name: EOS Data Analytics Domain Security
  slug: eos-data-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eos-data-analytics
tags:
- Company
- Satellite
- Analytics
- Agriculture
- Environmental
website: https://eos.com/
---
