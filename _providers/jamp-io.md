---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Client API for sending custom events and accessing analytics data.
  name: JAMP API
  slug: api
- description: 'JAMP API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: JAMP API
  slug: jamp-io-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/jamp-io/capabilities/jamp-io-capability-edges.yml
  title: JAMP Business Capability Map
  type: CapabilityMap
  url: capabilities/jamp-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/jamp-io/plans/jamp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jamp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jamp-io/rules/jamp-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jamp-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jamp-io/json-ld/jamp-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jamp-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/jamp-io/vocabulary/jamp-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jamp-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jamp-io/data-model/jamp-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jamp-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/jamp-io/conformance/jamp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jamp-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jamp-io/llms/jamp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jamp-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/jamp-io/well-known/jamp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jamp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jamp-io/hosts/jamp-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jamp-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/jamp-io/vendors/jamp-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jamp-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://jamp.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://jamp.io/docs/releases
- group: auth
  href: https://artifacts.apis.io/jamp-io/security/jamp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jamp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jamp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://jamp.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://jamp.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://jamp.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://jamp.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://jamp.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jamp.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jamp.io/privacy
coverage:
  checked: '2026-11-12'
  detail: Documentation provides only client-side JavaScript examples without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://jamp.io/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: JAMP provides an all‑in‑one analytics, error tracking, uptime monitoring and performance monitoring platform for AI agents and web sites. It offers a lightweight, privacy‑first script that collects custom events, real‑user metrics, server‑side errors and site audits without setting cookies or storing IP addresses. Users can view dashboards, set alerts and integrate via MCP. The service emphasizes GDPR compliance and no data selling.
image: https://jamp.io/opengraph-image?da2155b2f10a514b
json_schemas:
- name: PostApiCollectServerResponse
  property_count: 1
  slug: jamp-io-post-api-collect-server-response
- name: PostApiSourcemapsRequest
  property_count: 2
  slug: jamp-io-post-api-sourcemaps-request
- name: PostApiV1SitesIdAuditRequest
  property_count: 1
  slug: jamp-io-post-api-v1-sites-id-audit-request
- name: PostApiV1SitesIdUptimeRequest
  property_count: 1
  slug: jamp-io-post-api-v1-sites-id-uptime-request
- name: PostApiV1SitesRequest
  property_count: 2
  slug: jamp-io-post-api-v1-sites-request
jsonld:
- class_count: 5
  name: Jamp Io Context
  property_count: 7
  slug: jamp-io-context
layout: provider
modified: '2026-11-12'
name: JAMP
nav: Providers
network: true
overview: 'JAMP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Monitoring, Privacy, Artificial Intelligence, and Web.


  The JAMP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JAMP''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: JAMP Plans Pricing
  plan_count: 4
  slug: jamp-io-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: JAMP API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: jamp-io-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 35.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.27
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jamp-io/jamp-io-2026-12-08T221613.png
security:
- kind: domain-security
  name: JAMP Domain Security
  slug: jamp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jamp-io
tags:
- Analytics
- Monitoring
- Privacy
- Artificial Intelligence
- Web
website: https://jamp.io/
---
