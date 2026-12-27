---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'prxhub API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: prxhub API
  slug: prxhub-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/prxhub-com/plans/prxhub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prxhub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prxhub-com/rules/prxhub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/prxhub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/prxhub-com/json-ld/prxhub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prxhub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/prxhub-com/vocabulary/prxhub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prxhub-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prxhub-com/data-model/prxhub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prxhub-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/prxhub-com/cli/prxhub-com-cli.yml
  title: ''
  type: CLI
  url: cli/prxhub-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/prxhub-com/authentication/prxhub-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prxhub-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/prxhub-com/conformance/prxhub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prxhub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prxhub-com/llms/prxhub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prxhub-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/prxhub-com/well-known/prxhub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prxhub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prxhub-com/hosts/prxhub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prxhub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prxhub-com/vendors/prxhub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prxhub-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prxhub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prxhub.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://prxhub.com/pricing
- group: start
  title: ''
  type: Login
  url: https://prxhub.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://prxhub.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://prxhub.com/docs/getting-started/for-humans
- group: auth
  href: https://artifacts.apis.io/prxhub-com/security/prxhub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prxhub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prxhub.com/
coverage:
  checked: '2026-11-22'
  detail: Documentation is publicly accessible but provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://prxhub.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: prxhub is an open registry for multi‑provider AI research bundles (.prx). It offers a cache‑first searchable database of verifiable AI research data, enabling developers to discover and reuse AI research artifacts without redundant queries. Published by SecureCoders / Parallect.ai, the platform provides a public API, documentation, and open‑source tools for integration.
image: https://prxhub.com/opengraph-image?1f7d91810f64dc85
json_schemas:
- name: PostApiBundlesDraftIdClaimRequest
  property_count: 2
  slug: prxhub-com-post-api-bundles-draft-id-claim-request
- name: PostApiBundlesDraftIdSourceRequest
  property_count: 2
  slug: prxhub-com-post-api-bundles-draft-id-source-request
- name: PostApiBundlesDraftRequest
  property_count: 2
  slug: prxhub-com-post-api-bundles-draft-request
- name: PostApiBundlesIdCiteRequest
  property_count: 3
  slug: prxhub-com-post-api-bundles-id-cite-request
- name: PostApiBundlesPublishRequest
  property_count: 1
  slug: prxhub-com-post-api-bundles-publish-request
- name: PutApiBundlesDraftIdSynthesisRequest
  property_count: 2
  slug: prxhub-com-put-api-bundles-draft-id-synthesis-request
jsonld:
- class_count: 7
  name: Prxhub Com Context
  property_count: 10
  slug: prxhub-com-context
layout: provider
modified: '2026-11-22'
name: prxhub
nav: Providers
network: true
overview: 'prxhub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Research, Registry, research bundles, Open Source, and Agents.


  The prxhub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  prxhub''s developer surface includes CLI, authentication, pricing, documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: prxhub Plans Pricing
  plan_count: 1
  slug: prxhub-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: prxhub API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: prxhub-com-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 36.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.44
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: prxhub Authentication
  slug: prxhub-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: prxhub Domain Security
  slug: prxhub-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: prxhub-com
tags:
- AI Research
- Registry
- research bundles
- Open Source
- Agents
- MCP
website: https://prxhub.com/
---
