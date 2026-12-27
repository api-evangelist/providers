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
- group: auth
  href: https://artifacts.apis.io/locale/security/locale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locale-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/locale/llms/locale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/locale-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.locale.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.locale.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.locale.ai/workflows/building-a-workflow
- group: operate
  title: ''
  type: Support
  url: mailto:support@locale.ai
- group: start
  title: ''
  type: Login
  url: https://app.locale.ai
- group: company
  title: ''
  type: Website
  url: https://locale.ai
created: '2026-07-17'
description: Locale is a no-code workflow automation platform that lets operations, data, and engineering teams build, run, and monitor automated workflows without writing glue code. Its visual builder chains together apps and actions — HTTP requests, AI Actions, run-your-own code, email, Slack, PostgreSQL, Sendgrid, and Fireflies.ai — with flow controls such as conditional branching, delays, and list iterators, then passes data between steps to orchestrate real business processes. Workflows can be built, connected, debugged, and published from the Locale app, and the platform positions itself as an operational automation layer for teams that want internal alerting and process automation without a heavy engineering lift. Locale is backed by a16z. This profile was enriched from Locale's public documentation surface (docs.locale.ai); Locale publishes no first-party public REST API or OpenAPI at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/locale.png
layout: provider
modified: '2026-07-20'
name: Locale
nav: Providers
network: true
overview: 'Locale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workflow Automation, No-Code, Integration, and iPaaS.


  Locale''s developer surface includes documentation, getting-started guide, support, and 5 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locale/locale-2026-07-25T225424.png
security:
- kind: domain-security
  name: Locale Domain Security
  slug: locale-domain-security
  summary_line: TLSv1.3 · DMARC
slug: locale
tags:
- Company
- Workflow Automation
- No-Code
- Integration
- iPaaS
- Productivity
- AI Actions
website: https://locale.ai
---
