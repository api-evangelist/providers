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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at the Relay developer portal, but no machine‑readable contract was found.
  name: Relay API
  slug: relay-api
- baseURL: https://api.relaypro.com
  baseurl_source: declared
  description: Relay API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Relay API
  slug: relay-pro-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/relay-pro/rules/relay-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/relay-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/relay-pro/json-ld/relay-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relay-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/relay-pro/vocabulary/relay-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relay-pro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/relay-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/relay-pro/data-model/relay-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relay-pro-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.relaypro.com/
- group: design
  href: https://artifacts.apis.io/relay-pro/conformance/relay-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relay-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relay-pro/llms/relay-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relay-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/relay-pro/well-known/relay-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relay-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/relay-pro/hosts/relay-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relay-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/relay-pro/vendors/relay-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relay-pro-vendors.yml
- group: build
  href: https://artifacts.apis.io/relay-pro/packages/relay-pro-packages.yml
  title: ''
  type: SDKs
  url: packages/relay-pro-packages.yml
- group: build
  href: https://artifacts.apis.io/relay-pro/packages/relay-pro-packages.yml
  title: ''
  type: Packages
  url: packages/relay-pro-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.relaypro.com/portal/en/kb
- group: operate
  title: ''
  type: StatusPage
  url: https://status.relaypro.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://relaypro.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://relaypro.com/login/
- group: company
  title: ''
  type: Blog
  url: https://relaypro.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.relaypro.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/relaypro
- group: auth
  href: https://artifacts.apis.io/relay-pro/security/relay-pro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/relay-pro-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/relay-pro/security/relay-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relay-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relaypro.com
coverage:
  checked: '2026-12-17'
  detail: Developer portal pages return HTML and no OpenAPI/AsyncAPI/GraphQL spec was found despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://developer.relaypro.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Relay provides a system of action for physical operations, enabling frontline workers in industries such as manufacturing, food & beverage, automotive, and logistics to capture real‑time voice communications, translate them, and turn them into actionable operational data. The platform combines AI‑driven transcription, multilingual support, and purpose‑built hardware to reduce downtime, improve safety, and increase productivity across thousands of sites.
image: https://relaypro.com/wp-content/uploads/2026/09/hero-image.webp
json_schemas:
- name: GetSubscribersIdApiV1EventsResponse
  property_count: 5
  slug: relay-pro-get-subscribers-id-api-v1-events-response
- name: PostSubscribersIdApiV1AlertsRequest
  property_count: 2
  slug: relay-pro-post-subscribers-id-api-v1-alerts-request
- name: PostSubscribersIdApiV1AlertsResponse
  property_count: 1
  slug: relay-pro-post-subscribers-id-api-v1-alerts-response
- name: PostSubscribersIdApiV1BroadcastsRequest
  property_count: 2
  slug: relay-pro-post-subscribers-id-api-v1-broadcasts-request
jsonld:
- class_count: 4
  name: Relay Pro Context
  property_count: 8
  slug: relay-pro-context
layout: provider
modified: '2026-12-17'
name: Relay
nav: Providers
network: true
overview: 'Relay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Frontline, Artificial Intelligence, and Voice.


  The Relay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Relay''s developer surface includes support, pricing, engineering blog, documentation, and 19 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Relay API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: relay-pro-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 29.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relay Domain Security
  slug: relay-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Relay Trust Center
  slug: relay-pro-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: relay-pro
tags:
- Company
- Industrial
- Frontline
- Artificial Intelligence
- Voice
website: https://relaypro.com
---
