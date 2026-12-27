---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 2
  name: Turbometrics Agentic Access
  operation_count: 25
  slug: turbometrics-io-agentic-access
  summary_line: 25 operations · 8 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://turbometrics.io/api/v1
  baseurl_source: declared
  description: Your account, plan and API usage.
  name: Turbometrics Account API
  slug: turbometrics-io-account-api
- baseURL: https://turbometrics.io/api/v1
  baseurl_source: declared
  description: Alerts from monitoring.
  name: Turbometrics Alerts API
  slug: turbometrics-io-alerts-api
- baseURL: https://turbometrics.io/api/v1
  baseurl_source: declared
  description: Detected and reported changes, diagnoses and the WordPress inventory.
  name: Turbometrics Changes API
  slug: turbometrics-io-changes-api
- baseURL: https://turbometrics.io/api/v1
  baseurl_source: declared
  description: Monitored scan targets and their score history.
  name: Turbometrics Domains API
  slug: turbometrics-io-domains-api
- baseURL: https://turbometrics.io/api/v1
  baseurl_source: declared
  description: Real user monitoring of your websites. Starter plan and above.
  name: Turbometrics Live data (RUM) API
  slug: turbometrics-io-live-data-rum-api
- baseURL: https://turbometrics.io/api/v1
  baseurl_source: declared
  description: Start scans, read results, share and keep them.
  name: Turbometrics Scans API
  slug: turbometrics-io-scans-api
artifact_total: 23
asyncapis:
- description: ''
  name: Turbometrics Io Webhooks
  slug: turbometrics-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/turbometrics-io/capabilities/turbometrics-io-capability-edges.yml
  title: Turbometrics Business Capability Map
  type: CapabilityMap
  url: capabilities/turbometrics-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/turbometrics-io/agentic-access/turbometrics-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turbometrics-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/turbometrics-io/rate-limits/turbometrics-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turbometrics-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/turbometrics-io/plans/turbometrics-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turbometrics-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/turbometrics-io/rules/turbometrics-io-rules.yml
  title: ''
  type: Spectral
  url: rules/turbometrics-io-rules.yml
- group: design
  href: https://artifacts.apis.io/turbometrics-io/json-ld/turbometrics-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/turbometrics-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/turbometrics-io/vocabulary/turbometrics-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/turbometrics-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/turbometrics-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/turbometrics-io/asyncapi/turbometrics-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/turbometrics-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/turbometrics-io/data-model/turbometrics-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/turbometrics-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/turbometrics-io/authentication/turbometrics-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turbometrics-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/turbometrics-io/errors/turbometrics-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/turbometrics-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/turbometrics-io/conformance/turbometrics-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turbometrics-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/turbometrics-io/llms/turbometrics-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turbometrics-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/turbometrics-io/well-known/turbometrics-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turbometrics-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/turbometrics-io/hosts/turbometrics-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turbometrics-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/turbometrics-io/vendors/turbometrics-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turbometrics-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://turbometrics.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://turbometrics.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://turbometrics.io/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/turbometrics-io/security/turbometrics-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turbometrics-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turbometrics.io/
- group: docs
  title: ''
  type: Documentation
  url: https://turbometrics.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://turbometrics.io/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://turbometrics.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://turbometrics.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.turbometrics.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turbometrics.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turbometrics.io/privacy
- group: other
  title: ''
  type: Imprint
  url: https://turbometrics.io/imprint
created: '2026-11-27'
description: Turbometrics provides performance monitoring solutions for websites, offering GDPR‑compliant analytics hosted in Germany. Their platform delivers real‑time insights, concrete optimization recommendations, and supports integrations such as WordPress plugins. The service emphasizes data privacy, local data processing, and transparent reporting for businesses seeking to improve site speed and user experience.
image: https://turbometrics.io/images/og-image.png
json_schemas:
- name: Account
  property_count: 6
  slug: turbometrics-io-account
- name: Alert
  property_count: 13
  slug: turbometrics-io-alert
- name: Attribution
  property_count: 8
  slug: turbometrics-io-attribution
- name: RumAlert
  property_count: 13
  slug: turbometrics-io-rum-alert
- name: ScanListItem
  property_count: 9
  slug: turbometrics-io-scan-list-item
- name: Scan
  property_count: 13
  slug: turbometrics-io-scan
jsonld:
- class_count: 25
  name: Turbometrics Io Context
  property_count: 90
  slug: turbometrics-io-context
layout: provider
modified: '2026-11-27'
name: Turbometrics
nav: Providers
network: true
overview: 'Turbometrics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Alerts API, Changes API, and 3 more. Tagged areas include Company, Performance, Monitoring, GDPR, and Analytics.


  The Turbometrics catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Turbometrics'' developer surface includes authentication, changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Turbometrics Plans Pricing
  plan_count: 4
  slug: turbometrics-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Turbometrics Rate Limits
  slug: turbometrics-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Turbometrics API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: turbometrics-io-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.95
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Turbometrics Authentication
  slug: turbometrics-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Turbometrics Domain Security
  slug: turbometrics-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: turbometrics-io-alerts-mark-read
  slug: turbometrics-io-alerts-mark-read
  url: https://artifacts.apis.io/turbometrics-io/skills/turbometrics-io-alerts-mark-read.md
- name: turbometrics-io-report-and-list-changes
  slug: turbometrics-io-report-and-list-changes
  url: https://artifacts.apis.io/turbometrics-io/skills/turbometrics-io-report-and-list-changes.md
- name: turbometrics-io-start-and-retrieve-scan
  slug: turbometrics-io-start-and-retrieve-scan
  url: https://artifacts.apis.io/turbometrics-io/skills/turbometrics-io-start-and-retrieve-scan.md
slug: turbometrics-io
tags:
- Company
- Performance
- Monitoring
- GDPR
- Analytics
website: https://turbometrics.io/
---
