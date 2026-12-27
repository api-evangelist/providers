---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    operation_distinctiveness: na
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
api_count: 1
apis:
- description: 'Glance API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Glance API
  slug: glance-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/glance-com/rules/glance-com-rules.yml
  title: ''
  type: Spectral
  url: rules/glance-com-rules.yml
- group: design
  href: https://artifacts.apis.io/glance-com/json-ld/glance-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/glance-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/glance-com/vocabulary/glance-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glance-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/glance-com/data-model/glance-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glance-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/glance-com/authentication/glance-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glance-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/glance-com/conformance/glance-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glance-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glance-com/llms/glance-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glance-com-llms.txt
- group: other
  href: https://artifacts.apis.io/glance-com/a2a/glance-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/glance-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/glance-com/well-known/glance-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glance-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/glance-com/hosts/glance-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glance-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://glance.com/us/trust-center
- group: auth
  title: ''
  type: Security
  url: https://glance.com/us/legal/security
- group: commercial
  href: https://glance.com/privacy-policy?region=in
  title: ''
  type: PrivacyPolicy
  url: https://glance.com/privacy-policy?region=in&utm_source=realme
- group: company
  title: ''
  type: Newsroom
  url: https://glance.com/us/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://glance.com/us/about-us/leadership/piyush-shah
- group: auth
  href: https://artifacts.apis.io/glance-com/security/glance-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glance-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glance-com/security/glance-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glance-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://glance.com/us/glanceai/help
- group: start
  title: ''
  type: DeveloperPortal
  url: https://glance.com/us/glanceai/help
- group: start
  title: ''
  type: GettingStarted
  url: https://glance.com/us/glanceai/help/getting-started
- group: company
  title: ''
  type: Website
  url: https://glance.com/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing common spec URLs on the API and docs hosts.
  evidence:
  - status: 200
    url: https://docs.glance.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Glance is an AI‑powered shopping assistant that curates personalized product recommendations, predicts fashion trends, and enables users to shop across multiple brands via a conversational interface. The platform combines computer‑vision, natural‑language processing, and real‑time inventory data to deliver a seamless, agentic commerce experience, backed by over $600 million in capital and a team with 20+ years of combined leadership experience.
image: https://glance-web.glance-cdn.com/shared_image_54971287d5.png
json_schemas:
- name: PostAvatarV1GenerationTryRequest
  property_count: 2
  slug: glance-com-post-avatar-v1-generation-try-request
jsonld:
- class_count: 1
  name: Glance Com Context
  property_count: 2
  slug: glance-com-context
layout: provider
modified: '2026-11-10'
name: Glance
nav: Providers
network: true
overview: 'Glance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Shopping, Personalization, Commerce, and Fashion.


  The Glance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Glance''s developer surface includes authentication, documentation, getting-started guide, and 18 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Glance API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: glance-com-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 26.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.12
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 41.9
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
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
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glance-com/glance-com-2026-12-08T212437.png
security:
- kind: authentication
  name: Glance Authentication
  slug: glance-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Glance Domain Security
  slug: glance-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Glance Vulnerability Disclosure
  slug: glance-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: glance-com
tags:
- Artificial Intelligence
- Shopping
- Personalization
- Commerce
- Fashion
website: https://glance.com/
---
