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
- description: API for MetricHub AI coworker platform
  name: MetricHub API
  slug: metrichub-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/metrichub-app/hosts/metrichub-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metrichub-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/metrichub-app/vendors/metrichub-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metrichub-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metrichub.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metrichub.app/privacy
- group: start
  title: ''
  type: Login
  url: https://metrichub.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://metrichub.app/docs
- group: auth
  href: https://artifacts.apis.io/metrichub-app/security/metrichub-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metrichub-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metrichub.app/
coverage:
  checked: '2026-11-18'
  detail: No public API contract discovered; only documentation pages exist without machine‑readable specs.
  evidence:
  - status: 0
    url: https://api.metrichub.app/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: mhwork provides an AI coworker that operates directly on your desktop, integrating with tools like Word, Excel, PDF, email, Lark, DingTalk, and more. It offers local-first data handling, skill extensions via a marketplace, and supports multiple AI models including Claude, GPT, Gemini, and open-source options. Users can automate tasks such as document processing, meeting recap, and workflow automation, with free personal use and paid professional plans.
layout: provider
modified: '2026-11-18'
name: mhwork
nav: Providers
network: true
overview: 'mhwork is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Desktop, Integration, and Productivity.


  mhwork''s developer surface includes documentation and 7 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/metrichub-app/metrichub-app-2026-12-08T231002.png
security:
- kind: domain-security
  name: mhwork Domain Security
  slug: metrichub-app-domain-security
  summary_line: TLSv1.3
slug: metrichub-app
tags:
- Artificial Intelligence
- Automation
- Desktop
- Integration
- Productivity
website: https://metrichub.app/
---
