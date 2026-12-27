---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for InstaVision platform providing Instagram niche discovery and profile matching.
  name: InstaVision API
  slug: instavision-api
- description: 'InstaVision API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: InstaVision API
  slug: instavision-co-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/instavision-co/plans/instavision-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instavision-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/instavision-co/rules/instavision-co-rules.yml
  title: ''
  type: Spectral
  url: rules/instavision-co-rules.yml
- group: design
  href: https://artifacts.apis.io/instavision-co/json-ld/instavision-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instavision-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/instavision-co/vocabulary/instavision-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instavision-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/instavision-co/data-model/instavision-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instavision-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/instavision-co/conventions/instavision-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instavision-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/instavision-co/authentication/instavision-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instavision-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/instavision-co/conformance/instavision-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instavision-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/instavision-co/llms/instavision-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instavision-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/instavision-co/well-known/instavision-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instavision-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/instavision-co/hosts/instavision-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instavision-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/instavision-co/vendors/instavision-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instavision-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instavision.co/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://instavision.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instavision.co/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://instavision.co/guides
- group: start
  title: ''
  type: Login
  url: https://instavision.co/login
- group: commercial
  title: ''
  type: Pricing
  url: https://instavision.co/pricing.md
- group: auth
  href: https://artifacts.apis.io/instavision-co/security/instavision-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instavision-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instavision.co/
coverage:
  checked: '2026-11-12'
  detail: Documentation is provided as markdown pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://instavision.co/guides.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: InstaVision provides Instagram niche discovery for B2B agencies, allowing users to describe desired profiles in plain language. The platform reads Instagram profiles, checks conditions, and returns verified matches with proof, supporting use cases like market research, talent scouting, and competitive analysis. It offers a free starter and paid plans, with a focus on AI‑assisted profile matching and detailed evidence for each result.
image: https://instavision.co/opengraph-image-1jdwle?5c922546ba004b9a
json_schemas:
- name: PostAgentAuthRequest
  property_count: 2
  slug: instavision-co-post-agent-auth-request
jsonld:
- class_count: 1
  name: Instavision Co Context
  property_count: 2
  slug: instavision-co-context
layout: provider
modified: '2026-11-12'
name: InstaVision
nav: Providers
network: true
overview: 'InstaVision is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Instagram, Artificial Intelligence, Discovery, and Marketing.


  The InstaVision catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InstaVision''s developer surface includes authentication, support, documentation, pricing, and 16 more developer resources.'
plans:
- name: InstaVision Plans Pricing
  plan_count: 1
  slug: instavision-co-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: InstaVision API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: instavision-co-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 30.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 20.9
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.7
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
screenshot: https://apis.io/screenshots/instavision-co/instavision-co-2026-12-08T220821.png
security:
- kind: authentication
  name: InstaVision Authentication
  slug: instavision-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: InstaVision Domain Security
  slug: instavision-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instavision-co
tags:
- B2B
- Instagram
- Artificial Intelligence
- Discovery
- Marketing
website: https://instavision.co/
---
