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
    cli: half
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
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Obris provides a platform to centralize organizational knowledge and expose it via AI tools. The documentation describes experts, topics, and connectors, but no machine‑readable API contract was found
  name: Obris API
  slug: obris-api
- baseURL: https://api.obris.ai
  baseurl_source: declared
  description: 'Obris API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Obris API
  slug: obris-ai-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/obris-ai/capabilities/obris-ai-capability-edges.yml
  title: Obris Business Capability Map
  type: CapabilityMap
  url: capabilities/obris-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/obris-ai/plans/obris-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obris-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/obris-ai/rules/obris-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/obris-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/obris-ai/vocabulary/obris-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/obris-ai-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/obris-ai/cli/obris-ai-cli.yml
  title: ''
  type: CLI
  url: cli/obris-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/obris-ai/conformance/obris-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obris-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/obris-ai/well-known/obris-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obris-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/obris-ai/hosts/obris-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obris-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/obris-ai/vendors/obris-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obris-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.obris.ai/
- group: auth
  href: https://artifacts.apis.io/obris-ai/security/obris-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obris-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obris.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.obris.ai
- group: company
  title: ''
  type: Blog
  url: https://blog.obris.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://obris.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obris.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obris.ai/terms
coverage:
  checked: '2026-11-19'
  detail: Documentation is publicly accessible but provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.obris.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Obris provides a platform that centralizes organizational knowledge and makes it accessible across AI tools such as Claude, ChatGPT, and Codex. By syncing sources like Google Drive and Notion, Obris keeps information up‑to‑date and allows teams to query a curated AI expert for decisions, design rationale, and documentation, eliminating repetitive context sharing and improving productivity.
image: https://obris.ai/obris-og-image.png
layout: provider
modified: '2026-11-19'
name: Obris
nav: Providers
network: true
overview: 'Obris is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Knowledge Management, Productivity, Collaboration, and Platform.


  The Obris catalog on APIs.io includes 1 Spectral governance ruleset.


  Obris'' developer surface includes CLI, getting-started guide, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Obris Plans Pricing
  plan_count: 4
  slug: obris-ai-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Obris API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: obris-ai-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 28.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.34
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Obris Domain Security
  slug: obris-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: obris-ai
tags:
- Artificial Intelligence
- Knowledge Management
- Productivity
- Collaboration
- Platform
website: https://obris.ai/
---
