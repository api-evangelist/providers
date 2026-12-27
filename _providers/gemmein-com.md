---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Gemmein API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Gemmein API
  slug: gemmein-com-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/gemmein-com/rate-limits/gemmein-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gemmein-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gemmein-com/plans/gemmein-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gemmein-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gemmein-com/rules/gemmein-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gemmein-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gemmein-com/json-ld/gemmein-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gemmein-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gemmein-com/vocabulary/gemmein-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gemmein-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gemmein-com/data-model/gemmein-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gemmein-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gemmein-com/changelog/gemmein-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gemmein-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gemmein-com/authentication/gemmein-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gemmein-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gemmein-com/conformance/gemmein-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gemmein-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gemmein-com/llms/gemmein-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gemmein-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/gemmein-com/well-known/gemmein-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gemmein-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/gemmein-com/well-known/gemmein-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gemmein-com-security.txt
- group: agent
  href: https://artifacts.apis.io/gemmein-com/well-known/gemmein-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gemmein-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gemmein-com/hosts/gemmein-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gemmein-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gemmein-com/vendors/gemmein-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gemmein-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/gemmein-com/packages/gemmein-com-packages.yml
  title: ''
  type: SDKs
  url: packages/gemmein-com-packages.yml
- group: build
  href: https://artifacts.apis.io/gemmein-com/packages/gemmein-com-packages.yml
  title: ''
  type: Packages
  url: packages/gemmein-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gemmein.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.gemmein.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gemmein.com
- group: auth
  title: ''
  type: Security
  url: https://gemmein.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gemmein.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://gemmein.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gemmein.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gemmein.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gemmein.com/
- group: auth
  href: https://artifacts.apis.io/gemmein-com/security/gemmein-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gemmein-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gemmein-com/security/gemmein-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gemmein-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gemmein.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gemmein.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gemmein.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-09'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.gemmein.com/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Gemmein provides a platform that lets AI build and host web and mobile applications, handling sign‑in, data storage, payments, and AI tool integration. Users can develop locally for free, then deploy to their own domains, with built‑in authentication, Stripe payments, and serverless functions. The service emphasizes privacy, scalability, and seamless AI integration, offering SDKs and a developer portal for rapid app creation.
image: https://gemmein.com/og.jpg
json_schemas:
- name: GetServerInboxThreadsIdResponse
  property_count: 4
  slug: gemmein-com-get-server-inbox-threads-id-response
- name: GetServerInboxThreadsResponse
  property_count: 4
  slug: gemmein-com-get-server-inbox-threads-response
- name: PostAiRunToolResponse
  property_count: 1
  slug: gemmein-com-post-ai-run-tool-response
- name: PostHooksAppidNameResponse
  property_count: 2
  slug: gemmein-com-post-hooks-appid-name-response
- name: PostServerPeopleIdCreditsSpendResponse
  property_count: 10
  slug: gemmein-com-post-server-people-id-credits-spend-response
- name: PostServerPeopleResponse
  property_count: 2
  slug: gemmein-com-post-server-people-response
jsonld:
- class_count: 11
  name: Gemmein Com Context
  property_count: 31
  slug: gemmein-com-context
layout: provider
modified: '2026-11-09'
name: Gemmein
nav: Providers
network: true
overview: 'Gemmein is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Platform, Hosting, and Payments.


  The Gemmein catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gemmein''s developer surface includes changelog, authentication, support, API reference, getting-started guide, documentation, and 25 more developer resources.'
plans:
- name: Gemmein Plans Pricing
  plan_count: 3
  slug: gemmein-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 6
  name: Gemmein Rate Limits
  slug: gemmein-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Gemmein API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: gemmein-com-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.33
      facet: regulatory
      mean: 19.5
      score: 28.4
      weight: 0.15
    base: 45.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.0
  coverage:
    artifact_dirs: 22
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 66.7
  previous_composite: 47.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gemmein-com/gemmein-com-2026-12-08T211536.png
security:
- kind: authentication
  name: Gemmein Authentication
  slug: gemmein-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gemmein Domain Security
  slug: gemmein-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gemmein Vulnerability Disclosure
  slug: gemmein-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gemmein-com
tags:
- Company
- Artificial Intelligence
- Platform
- Hosting
- Payments
website: https://gemmein.com/
---
