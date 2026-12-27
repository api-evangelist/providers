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
- baseURL: https://app.thinqos.com
  baseurl_source: declared
  description: thinqOS API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: thinqOS API
  slug: thinqos-com-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/thinqos-com/rules/thinqos-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thinqos-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thinqos-com/json-ld/thinqos-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thinqos-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thinqos-com/vocabulary/thinqos-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thinqos-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thinqos-com/data-model/thinqos-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thinqos-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/thinqos-com/conformance/thinqos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thinqos-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thinqos-com/llms/thinqos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thinqos-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thinqos-com/well-known/thinqos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thinqos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thinqos-com/hosts/thinqos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thinqos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thinqos-com/vendors/thinqos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thinqos-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://thinqos.com/trust
- group: auth
  href: https://artifacts.apis.io/thinqos-com/security/thinqos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thinqos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thinqos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://thinqos.com/getting-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thinqos.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thinqos.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://app.thinqos.com/openapi.json
  - status: 401
    url: https://thinqos.com/mcp
  - status: 401
    url: https://app.thinqos.com/mcp
  - status: 200
    url: https://thinqos.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: thinqOS is an AI‑native platform that provides a cognitive layer called the Mind, enabling people, agents and organizations to retain context, commitments and lessons across tools and models. Built by AI4Outcomes and operated by DeMers IT Inc., thinqOS helps businesses automate recurring work, preserve institutional knowledge, and scale without hiring more staff. The platform offers a governed Mind that accumulates experience, supports decision‑making, and integrates with various AI tools, aiming to make AI work more reliably and transparently for enterprises.
image: https://thinqos.com/assets/og-brand-5a6641671653.png
json_schemas:
- name: PostApiImprintsNativeMemoryRequest
  property_count: 4
  slug: thinqos-com-post-api-imprints-native-memory-request
- name: PostMcpRequest
  property_count: 4
  slug: thinqos-com-post-mcp-request
jsonld:
- class_count: 2
  name: Thinqos Com Context
  property_count: 8
  slug: thinqos-com-context
layout: provider
modified: '2026-11-26'
name: thinqOS
nav: Providers
network: true
overview: 'thinqOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Platform, Cognitive layer, Digital agents, and AI-native business.


  The thinqOS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  thinqOS''s developer surface includes documentation and 14 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: thinqOS API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: thinqos-com-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 21.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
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
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: thinqOS Domain Security
  slug: thinqos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: thinqos-com
tags:
- AI Platform
- Cognitive layer
- Digital agents
- AI-native business
website: https://thinqos.com/
---
