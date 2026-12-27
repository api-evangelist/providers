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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodpath.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodpath.com/privacy
- group: start
  title: ''
  type: Login
  url: https://my.goodpath.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.goodpath.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goodpath
- group: other
  href: https://artifacts.apis.io/goodpath/hosts/goodpath-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/goodpath-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodpath/vendors/goodpath-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/goodpath-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goodpath/security/goodpath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodpath-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodpath.com
coverage:
  checked: '2026-12-02'
  detail: The provider website does not expose any machine‑readable API specification such as OpenAPI, GraphQL SDL, or AsyncAPI.
  evidence:
  - status: 404
    url: https://api.goodpath.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Goodpath delivers whole‑person, integrative care for obesity and cardiometabolic conditions. It offers employer‑direct GLP‑1 access through its WeightRx program, combining personalized nutrition, movement, medication support, and clinical coaching to improve health outcomes across multiple conditions. The platform integrates digital health tools, data‑driven insights, and a multidisciplinary medical team to support members in achieving sustainable weight loss and better metabolic health, while providing employers with measurable outcomes and cost‑effective solutions.
image: https://goodpath-cms.payloadcms.app/media/New%20Homepage%20SEO%20-%202026.06.png
layout: provider
modified: '2026-12-02'
name: Goodpath
nav: Providers
network: true
overview: Goodpath is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Integrative Care, Obesity, and Cardiometabolic.
random_paper: 14
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodpath/goodpath-2026-12-08T212914.png
security:
- kind: domain-security
  name: Goodpath Domain Security
  slug: goodpath-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodpath
tags:
- Company
- Healthcare
- Integrative Care
- Obesity
- Cardiometabolic
website: https://www.goodpath.com
---
