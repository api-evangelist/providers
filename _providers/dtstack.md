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
api_count: 1
apis:
- description: Data service and API management platform
  name: DataAPI
  slug: dataapi
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/dtstack/hosts/dtstack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dtstack-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dtstack.com/zh-cn/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dtstack.com/zh-cn/privacy/
- group: auth
  href: https://artifacts.apis.io/dtstack/security/dtstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dtstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dtstack.com
- group: commercial
  href: https://artifacts.apis.io/dtstack/terms/dtstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dtstack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dtstack/privacy/dtstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dtstack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dtstack/eligibility/dtstack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dtstack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dtstack/ai-preferences/dtstack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dtstack-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dtstack/data-license/dtstack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dtstack-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: Documentation pages are HTML without published OpenAPI or other machine-readable contracts.
  evidence:
  - status: 200
    url: https://www.dtstack.com/zh-cn/products/dataapi/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-24'
description: Dtstack provides a leading multimodal big data infrastructure platform and AI application services. It offers data storage, computing, governance, and analytics solutions for enterprises, covering AI data foundations, data pipelines, and intelligent operations across industries such as energy, finance, and manufacturing.
image: https://www.dtstack.com/cms-media/2026-newweb-dt/OG_0a5c9f9a33.png
layout: provider
modified: '2026-10-24'
name: Dtstack
nav: Providers
network: true
overview: Dtstack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Big Data, Artificial Intelligence, Cloud, and Enterprise.
random_paper: 30
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.01
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dtstack/dtstack-2026-11-03T131211.png
security:
- kind: domain-security
  name: Dtstack Domain Security
  slug: dtstack-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dtstack
tags:
- Company
- Big Data
- Artificial Intelligence
- Cloud
- Enterprise
website: https://www.dtstack.com
---
