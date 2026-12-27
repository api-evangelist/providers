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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Gnosari platform providing conversational intake and survey capabilities.
  name: Gnosari API
  slug: gnosari-api
- description: 'Gnosari API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Gnosari API
  slug: gnosari-com-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/gnosari-com/rules/gnosari-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gnosari-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gnosari-com/json-ld/gnosari-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gnosari-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gnosari-com/vocabulary/gnosari-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gnosari-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gnosari-com/data-model/gnosari-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gnosari-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gnosari-com/conformance/gnosari-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gnosari-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gnosari-com/llms/gnosari-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gnosari-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gnosari-com/well-known/gnosari-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gnosari-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gnosari-com/hosts/gnosari-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gnosari-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gnosari-com/vendors/gnosari-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gnosari-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gnosari.com/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://gnosari.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gnosari.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gnosari.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.gnosari.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gnosari
- group: company
  title: ''
  type: Blog
  url: https://gnosari.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://gnosari.com/blog/reduce-agency-onboarding-time-ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gnosari.com/
- group: auth
  href: https://artifacts.apis.io/gnosari-com/security/gnosari-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gnosari-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gnosari.com/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found; attempts at common spec URLs returned HTML.
  evidence:
  - status: 200
    url: https://api.gnosari.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Gnosari provides AI-powered intake, surveys and FAQs in conversation, enabling businesses to collect detailed information via links or QR codes without traditional forms. The platform offers a conversational interface that captures user responses, streamlines data collection, and integrates with existing workflows.
image: https://gnosari.com/assets/og-image.png?v=2e3fa793
json_schemas:
- name: PostHooksCatchCatchidAbcdefRequest
  property_count: 7
  slug: gnosari-com-post-hooks-catch-catchid-abcdef-request
- name: PostHooksCatchCatchidBcdefghRequest
  property_count: 7
  slug: gnosari-com-post-hooks-catch-catchid-bcdefgh-request
- name: PostHooksCatchCatchidBcdefghResponse
  property_count: 1
  slug: gnosari-com-post-hooks-catch-catchid-bcdefgh-response
- name: PostHooksCatchCatchidInsuredRequest
  property_count: 12
  slug: gnosari-com-post-hooks-catch-catchid-insured-request
jsonld:
- class_count: 4
  name: Gnosari Com Context
  property_count: 13
  slug: gnosari-com-context
layout: provider
modified: '2026-11-10'
name: Gnosari
nav: Providers
network: true
overview: 'Gnosari is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Conversations, Surveys, Data Collection, and Integration.


  The Gnosari catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gnosari''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Gnosari API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: gnosari-com-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 28.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.69
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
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
screenshot: https://apis.io/screenshots/gnosari-com/gnosari-com-2026-12-08T212614.png
security:
- kind: domain-security
  name: Gnosari Domain Security
  slug: gnosari-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gnosari-com
tags:
- Artificial Intelligence
- Conversations
- Surveys
- Data Collection
- Integration
website: https://gnosari.com/
---
