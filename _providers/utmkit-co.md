---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: UTMKit Agentic Access
  operation_count: 25
  slug: utmkit-co-agentic-access
  summary_line: 25 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.utmkit.co
  baseurl_source: declared
  description: The analytics API from UTMKit, for analytics.
  name: UTMKit Analytics API
  slug: utmkit-co-analytics-api
- baseURL: https://app.utmkit.co
  baseurl_source: declared
  description: The campaigns API from UTMKit, for campaigns.
  name: UTMKit Campaigns API
  slug: utmkit-co-campaigns-api
- baseURL: https://app.utmkit.co
  baseurl_source: declared
  description: The conversions API from UTMKit, for conversions.
  name: UTMKit Conversions API
  slug: utmkit-co-conversions-api
- baseURL: https://app.utmkit.co
  baseurl_source: declared
  description: The links API from UTMKit, for links.
  name: UTMKit Links API
  slug: utmkit-co-links-api
- baseURL: https://app.utmkit.co
  baseurl_source: declared
  description: The reports API from UTMKit, for reports.
  name: UTMKit Reports API
  slug: utmkit-co-reports-api
- baseURL: https://app.utmkit.co
  baseurl_source: declared
  description: The rules API from UTMKit, for rules.
  name: UTMKit Rules API
  slug: utmkit-co-rules-api
- baseURL: https://app.utmkit.co
  baseurl_source: declared
  description: The tags API from UTMKit, for tags.
  name: UTMKit Tags API
  slug: utmkit-co-tags-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/utmkit-co/capabilities/utmkit-co-capability-edges.yml
  title: UTMKit Business Capability Map
  type: CapabilityMap
  url: capabilities/utmkit-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/utmkit-co/agentic-access/utmkit-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/utmkit-co-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/utmkit-co/rate-limits/utmkit-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/utmkit-co-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/utmkit-co/rules/utmkit-co-rules.yml
  title: ''
  type: Spectral
  url: rules/utmkit-co-rules.yml
- group: design
  href: https://artifacts.apis.io/utmkit-co/json-ld/utmkit-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/utmkit-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/utmkit-co/vocabulary/utmkit-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/utmkit-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/utmkit-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/utmkit-co/data-model/utmkit-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/utmkit-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/utmkit-co/conventions/utmkit-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/utmkit-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/utmkit-co/errors/utmkit-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/utmkit-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/utmkit-co/conformance/utmkit-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/utmkit-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/utmkit-co/llms/utmkit-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utmkit-co-llms.txt
- group: other
  href: https://artifacts.apis.io/utmkit-co/a2a/utmkit-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/utmkit-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/utmkit-co/well-known/utmkit-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/utmkit-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/utmkit-co/hosts/utmkit-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/utmkit-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/utmkit-co/vendors/utmkit-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/utmkit-co-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.utmkit.co/users/log-in
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.utmkit.co/en/get-started
- group: auth
  href: https://artifacts.apis.io/utmkit-co/authentication/utmkit-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/utmkit-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/utmkit-co/security/utmkit-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utmkit-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utmkit.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.utmkit.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.utmkit.co/en/developers/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://utmkit.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utmkit.co/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utmkit.co/legal/privacy/
created: '2026-11-27'
description: UTMKit provides a unified workspace for creating, managing, and analyzing UTM parameters, short links, QR codes, and click analytics. Leveraging AI chat, users can generate trackable links in natural language, enforce naming conventions, and view real‑time performance metrics—all without leaving the conversation interface. The platform offers a MCP server for seamless integration with AI assistants, supporting tools like Claude, Cursor, and others.
image: https://utmkit.co/assets/og-en.png
json_schemas:
- name: ConversionInput
  property_count: 7
  slug: utmkit-co-conversion-input
- name: Conversion
  property_count: 10
  slug: utmkit-co-conversion
- name: LinkInput
  property_count: 16
  slug: utmkit-co-link-input
- name: Link
  property_count: 19
  slug: utmkit-co-link
- name: LinkUpdateInput
  property_count: 14
  slug: utmkit-co-link-update-input
- name: Report
  property_count: 7
  slug: utmkit-co-report
jsonld:
- class_count: 26
  name: Utmkit Co Context
  property_count: 57
  slug: utmkit-co-context
layout: provider
modified: '2026-11-27'
name: UTMKit
nav: Providers
network: true
overview: 'UTMKit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analytics API, Campaigns API, Conversions API, and 4 more. Tagged areas include Company, UTM, URL Shorteners, Artificial Intelligence, and Analytics.


  The UTMKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UTMKit''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, and 21 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 2
  name: UTMKit Rate Limits
  slug: utmkit-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: UTMKit API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: utmkit-co-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.09
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UTMKit Authentication
  slug: utmkit-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: UTMKit Domain Security
  slug: utmkit-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: utmkit-co-create-and-list-tags
  slug: utmkit-co-create-and-list-tags
  url: https://artifacts.apis.io/utmkit-co/skills/utmkit-co-create-and-list-tags.md
- name: utmkit-co-create-and-view-link
  slug: utmkit-co-create-and-view-link
  url: https://artifacts.apis.io/utmkit-co/skills/utmkit-co-create-and-view-link.md
- name: utmkit-co-create-campaign
  slug: utmkit-co-create-campaign
  url: https://artifacts.apis.io/utmkit-co/skills/utmkit-co-create-campaign.md
- name: utmkit-co-manage-rules
  slug: utmkit-co-manage-rules
  url: https://artifacts.apis.io/utmkit-co/skills/utmkit-co-manage-rules.md
slug: utmkit-co
tags:
- Company
- UTM
- URL Shorteners
- Artificial Intelligence
- Analytics
website: https://utmkit.co/
---
