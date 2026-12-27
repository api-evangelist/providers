---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Analytics API documented at Zenovay Docs
  name: Zenovay Analytics API
  slug: zenovay-analytics-api
- baseURL: https://api.zenovay.com
  baseurl_source: declared
  description: Zenovay API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Zenovay API
  slug: zenovay-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Zenovay Com Webhooks
  slug: zenovay-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/zenovay-com/plans/zenovay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenovay-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zenovay-com/rules/zenovay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zenovay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zenovay-com/json-ld/zenovay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zenovay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zenovay-com/vocabulary/zenovay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zenovay-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zenovay-com/asyncapi/zenovay-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zenovay-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zenovay-com/data-model/zenovay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zenovay-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/zenovay-com/cli/zenovay-com-cli.yml
  title: ''
  type: CLI
  url: cli/zenovay-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/zenovay-com/changelog/zenovay-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zenovay-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/zenovay-com/authentication/zenovay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenovay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/zenovay-com/conformance/zenovay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenovay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zenovay-com/llms/zenovay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenovay-com-llms.txt
- group: other
  href: https://artifacts.apis.io/zenovay-com/a2a/zenovay-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zenovay-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/zenovay-com/well-known/zenovay-com-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenovay-com-tools-security.txt
- group: auth
  href: https://artifacts.apis.io/zenovay-com/well-known/zenovay-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenovay-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/zenovay-com/well-known/zenovay-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenovay-com-security.txt
- group: auth
  href: https://artifacts.apis.io/zenovay-com/well-known/zenovay-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenovay-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/zenovay-com/well-known/zenovay-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenovay-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/zenovay-com/well-known/zenovay-com-auth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenovay-com-auth-security.txt
- group: auth
  href: https://artifacts.apis.io/zenovay-com/well-known/zenovay-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenovay-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/zenovay-com/well-known/zenovay-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenovay-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/zenovay-com/well-known/zenovay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenovay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zenovay-com/hosts/zenovay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zenovay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zenovay-com/vendors/zenovay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zenovay-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://zenovay.com/en/integrations/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zenovay.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.zenovay.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zenovay.com
- group: auth
  title: ''
  type: Security
  url: https://zenovay.com/en/legal/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zenovay.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://zenovay.com/en/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.zenovay.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://zenovay.com/en/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zenovay.com/en/getting-started/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zenovay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zenovay.com\\\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zenovay.com/en/api/external-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenovay
- group: auth
  href: https://artifacts.apis.io/zenovay-com/security/zenovay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zenovay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zenovay-com/security/zenovay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenovay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zenovay.com/
coverage:
  checked: '2026-11-29'
  detail: API reference page is a JavaScript‑rendered SPA, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://docs.zenovay.com/en/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Zenovay provides revenue-focused analytics for startups, helping entrepreneurs track marketing channels, customer acquisition, and real-time revenue. The platform offers a 2‑minute setup, visual dashboards, and tools to score visitor value, optimize ROI, and simplify analytics compared to traditional solutions like Google Analytics.
image: https://zenovay.com/og-image-v4.png
json_schemas:
- name: GetApiExternalV1AnalyticsWebsiteidResponse
  property_count: 7
  slug: zenovay-com-get-api-external-v1-analytics-websiteid-response
- name: GetERealtimeWebsiteidResponse
  property_count: 11
  slug: zenovay-com-get-erealtime-websiteid-response
- name: GetEStatsTrackingcodeResponse
  property_count: 11
  slug: zenovay-com-get-estats-trackingcode-response
- name: GetETrackingcodeStatusResponse
  property_count: 4
  slug: zenovay-com-get-etrackingcode-status-response
- name: GetTrackRealtimeWebsiteidResponse
  property_count: 3
  slug: zenovay-com-get-track-realtime-websiteid-response
- name: GetWebsitesResponse
  property_count: 7
  slug: zenovay-com-get-websites-response
jsonld:
- class_count: 9
  name: Zenovay Com Context
  property_count: 34
  slug: zenovay-com-context
layout: provider
modified: '2026-11-29'
name: Zenovay
nav: Providers
network: true
overview: 'Zenovay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Software-as-a-Service, Revenue, Startups, and Marketing.


  The Zenovay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zenovay''s developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, getting-started guide, and 33 more developer resources.'
plans:
- name: Zenovay Plans Pricing
  plan_count: 4
  slug: zenovay-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Zenovay API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: zenovay-com-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 49.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zenovay Authentication
  slug: zenovay-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zenovay Domain Security
  slug: zenovay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zenovay Vulnerability Disclosure
  slug: zenovay-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zenovay-com
tags:
- Analytics
- Software-as-a-Service
- Revenue
- Startups
- Marketing
website: https://zenovay.com/
---
