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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/datumo/changelog/datumo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datumo-changelog.yml
- group: agent
  href: https://artifacts.apis.io/datumo/llms/datumo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datumo-llms.txt
- group: agent
  href: https://artifacts.apis.io/datumo/well-known/datumo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datumo-well-known.yml
- group: other
  href: https://artifacts.apis.io/datumo/hosts/datumo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datumo-hosts.yml
- group: other
  href: https://artifacts.apis.io/datumo/vendors/datumo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datumo-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.datumo.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.datumo.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datumo.com/documentation/readme/quickstart
- group: auth
  href: https://artifacts.apis.io/datumo/security/datumo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datumo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datumo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open.datumo.com/en/
- group: company
  title: ''
  type: Blog
  url: https://datumo.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://datumo.com/contact_datumo/
- group: commercial
  title: ''
  type: Pricing
  url: https://datumo.com/paid-dataset/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stump-shark-f56.notion.site/DATUMO-Privacy-Policy-7eeb73c3d8044a058dce8e3057a4df2b
coverage:
  checked: '2026-10-16'
  detail: Documentation is served as a JavaScript‑rendered GitBook site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.datumo.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-16'
description: Datumo provides an advanced LLM evaluation platform that offers automated generation of golden question sets, custom metric support, and comprehensive red‑team testing for AI models. Their services include Datumo Eval for model benchmarking, AI Red Team for adversarial analysis, and a dataset store with premium and open datasets for training and evaluation. The platform aims to help developers and researchers improve LLM performance, safety, and reliability through detailed analytics and actionable insights.
image: https://datumo.com/wp-content/uploads/2024/08/back_3.webp
layout: provider
modified: '2026-10-16'
name: Datumo
nav: Providers
network: true
overview: 'Datumo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Evaluation, LLM, and Platform.


  Datumo''s developer surface includes changelog, getting-started guide, documentation, engineering blog, support, pricing, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datumo/datumo-2026-11-03T130315.png
security:
- kind: domain-security
  name: Datumo Domain Security
  slug: datumo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: datumo
tags:
- Company
- Artificial Intelligence
- Evaluation
- LLM
- Platform
website: https://datumo.com/
---
