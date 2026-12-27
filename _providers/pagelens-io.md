---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API providing access to analytics data, events, and AI visibility metrics. Documentation at https://pagelens.io/docs/api.
  name: PageLens API
  slug: pagelens-api
- baseURL: https://app.pagelens.io
  baseurl_source: declared
  description: 'PageLens API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PageLens API
  slug: pagelens-io-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/pagelens-io/capabilities/pagelens-io-capability-edges.yml
  title: PageLens Business Capability Map
  type: CapabilityMap
  url: capabilities/pagelens-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/pagelens-io/rules/pagelens-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pagelens-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pagelens-io/json-ld/pagelens-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagelens-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagelens-io/vocabulary/pagelens-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagelens-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pagelens-io/data-model/pagelens-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagelens-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pagelens-io/authentication/pagelens-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagelens-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pagelens-io/conformance/pagelens-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagelens-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagelens-io/llms/pagelens-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagelens-io-llms.txt
- group: other
  href: https://artifacts.apis.io/pagelens-io/hosts/pagelens-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagelens-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pagelens-io/security/pagelens-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagelens-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagelens.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pagelens.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://pagelens.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://pagelens.io/docs/install
- group: company
  title: ''
  type: Blog
  url: https://pagelens.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagelens.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagelens.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pagelens.io/pricing
coverage:
  checked: '2026-11-20'
  detail: API reference page is HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://pagelens.io/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: PageLens provides cookieless website analytics powered by AI, offering visibility into how AI assistants like ChatGPT, Claude, and Perplexity read and interact with your site. It delivers real‑time traffic insights, revenue attribution, and privacy‑first data handling without storing IP addresses, supporting EU‑hosted cloud infrastructure and integrations with Stripe and Paddle.
image: https://pagelens.io/og.png
json_schemas:
- name: PostApiSitesIdFunnelRequest
  property_count: 1
  slug: pagelens-io-post-api-sites-id-funnel-request
- name: PostApiTrackRequest
  property_count: 7
  slug: pagelens-io-post-api-track-request
jsonld:
- class_count: 2
  name: Pagelens Io Context
  property_count: 8
  slug: pagelens-io-context
layout: provider
modified: '2026-11-20'
name: PageLens
nav: Providers
network: true
overview: 'PageLens is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Artificial Intelligence, Privacy, Cookieless, and Web Analytics.


  The PageLens catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PageLens'' developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 12 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: PageLens API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: pagelens-io-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 26.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PageLens Authentication
  slug: pagelens-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PageLens Domain Security
  slug: pagelens-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pagelens-io
tags:
- Analytics
- Artificial Intelligence
- Privacy
- Cookieless
- Web Analytics
website: https://pagelens.io/
---
