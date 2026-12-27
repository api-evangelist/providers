---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Measure Agentic Access
  operation_count: 103
  slug: measure-sh-agentic-access
  summary_line: 103 operations · 31 acting
api_count: 2
apis:
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Alerts raised for an app.
  name: Measure Alerts API
  slug: measure-sh-alerts-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: App journey, metrics, filters, settings, builds and configuration.
  name: Measure Apps API
  slug: measure-sh-apps-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Sign in, session validation, token refresh and sign out.
  name: Measure Auth API
  slug: measure-sh-auth-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Bug report listing, details and status updates.
  name: Measure Bug Reports API
  slug: measure-sh-bug-reports-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Upload build sizes, build mappings and Over-The-Air patch mappings.
  name: Measure Builds API
  slug: measure-sh-builds-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Fetch the SDK configuration for the app.
  name: Measure Config API
  slug: measure-sh-config-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Sessions, errors, launch time, span duration and memory usage by device model.
  name: Measure Devices API
  slug: measure-sh-devices-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Error groups, error details and error plots.
  name: Measure Errors API
  slug: measure-sh-errors-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Ingest batches of events, spans and attachments.
  name: Measure Events API
  slug: measure-sh-events-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Funnels, their conversion, trends and what happens between their steps.
  name: Measure Funnels API
  slug: measure-sh-funnels-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Memory trends by app version, device-tier percentiles and high-memory sessions.
  name: Measure Memory API
  slug: measure-sh-memory-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Network request domains, paths, trends and plots.
  name: Measure Network Requests API
  slug: measure-sh-network-requests-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: User notification preferences.
  name: Measure Prefs API
  slug: measure-sh-prefs-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Profiles captured on Android by trigger-based profiling.
  name: Measure Profiles API
  slug: measure-sh-profiles-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Session listing, session plots and session replays.
  name: Measure Sessions API
  slug: measure-sh-sessions-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Team management, apps, members, invites, usage and Slack integration.
  name: Measure Teams API
  slug: measure-sh-teams-api
- baseURL: https://api.measure.sh
  baseurl_source: declared
  description: Root spans, span listings and traces.
  name: Measure Traces API
  slug: measure-sh-traces-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/measure-sh/capabilities/measure-sh-capability-edges.yml
  title: Measure Business Capability Map
  type: CapabilityMap
  url: capabilities/measure-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/measure-sh/agentic-access/measure-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/measure-sh-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/measure-sh/plans/measure-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/measure-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/measure-sh/rules/measure-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/measure-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/measure-sh/json-ld/measure-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/measure-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/measure-sh/vocabulary/measure-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/measure-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/measure-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/measure-sh/data-model/measure-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/measure-sh-data-model.yml
- group: auth
  href: https://artifacts.apis.io/measure-sh/authentication/measure-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/measure-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/measure-sh/errors/measure-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/measure-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/measure-sh/conformance/measure-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/measure-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/measure-sh/llms/measure-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/measure-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/measure-sh/hosts/measure-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/measure-sh-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://measure.sh/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://measure.sh/security
- group: start
  title: ''
  type: Sandbox
  url: https://measure.sh/sandbox/overview
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://measure.sh/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://measure.sh/pricing
- group: start
  title: ''
  type: Login
  url: https://measure.sh/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://measure.sh/docs
- group: company
  title: ''
  type: Blog
  url: https://measure.sh/blog
- group: docs
  title: ''
  type: APIReference
  url: https://measure.sh/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://measure.sh/docs/getting-started/android
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.measure.sh\
- group: auth
  href: https://artifacts.apis.io/measure-sh/security/measure-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/measure-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/measure-sh/security/measure-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/measure-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://measure.sh/
created: '2026-11-18'
description: Measure provides an open source mobile app monitoring and crash reporting platform. It offers session replays, performance traces, bug reports, user journeys, funnels, and network performance monitoring. Built by mobile developers for mobile developers, it aims to be an open source alternative to Firebase Crashlytics, delivering rich context, automatic data capture, and adaptive data collection controls.
image: https://measure.sh/images/social_preview.png
json_schemas:
- name: DeviceDurationRow
  property_count: 7
  slug: measure-sh-device-duration-row
- name: DeviceErrorsRow
  property_count: 9
  slug: measure-sh-device-errors-row
- name: DeviceMemoryRow
  property_count: 8
  slug: measure-sh-device-memory-row
- name: DeviceSessionsRow
  property_count: 5
  slug: measure-sh-device-sessions-row
- name: FilterKey
  property_count: 7
  slug: measure-sh-filter-key
- name: Funnel
  property_count: 11
  slug: measure-sh-funnel
jsonld:
- class_count: 20
  name: Measure Sh Context
  property_count: 60
  slug: measure-sh-context
layout: provider
modified: '2026-11-18'
name: Measure
nav: Providers
network: true
overview: 'Measure publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Alerts API, Apps API, Auth API, and 14 more. Tagged areas include Mobile, Monitoring, Open Source, Crash Reporting, and Observability.


  The Measure catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Measure''s developer surface includes authentication, sandbox, pricing, documentation, engineering blog, API reference, getting-started guide, and 20 more developer resources.'
plans:
- name: Measure Plans Pricing
  plan_count: 2
  slug: measure-sh-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Measure API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 10
  slug: measure-sh-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.62
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Measure Authentication
  slug: measure-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Measure Domain Security
  slug: measure-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Measure Vulnerability Disclosure
  slug: measure-sh-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: measure-sh-auth-signin
  slug: measure-sh-auth-signin
  url: https://artifacts.apis.io/measure-sh/skills/measure-sh-auth-signin.md
- name: measure-sh-create-and-pin-funnel
  slug: measure-sh-create-and-pin-funnel
  url: https://artifacts.apis.io/measure-sh/skills/measure-sh-create-and-pin-funnel.md
slug: measure-sh
tags:
- Mobile
- Monitoring
- Open Source
- Crash Reporting
- Observability
website: https://measure.sh/
---
