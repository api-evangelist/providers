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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Hatchable platform as described in documentation.
  name: Hatchable API
  slug: hatchable-api
- description: 'Hatchable API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Hatchable API
  slug: hatchable-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/hatchable-com/plans/hatchable-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hatchable-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hatchable-com/rules/hatchable-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hatchable-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hatchable-com/vocabulary/hatchable-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hatchable-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hatchable-com/conformance/hatchable-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hatchable-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hatchable-com/well-known/hatchable-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hatchable-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hatchable-com/hosts/hatchable-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hatchable-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hatchable.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://hatchable.com/console/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hatchable.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hatchable.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://hatchable.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.hatchable.com/
- group: auth
  href: https://artifacts.apis.io/hatchable-com/security/hatchable-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hatchable-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hatchable.com/
coverage:
  checked: '2026-11-11'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC spec was found.
  evidence:
  - status: 200
    url: https://hatchable.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: 'hatchable-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://hatchable.com/og-image.png?v=5
layout: provider
modified: '2026-11-11'
name: Hatchable
nav: Providers
network: true
overview: 'Hatchable is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI App Builder, Low-Code, Web Hosting, Database, and No-Code.


  The Hatchable catalog on APIs.io includes 1 Spectral governance ruleset.


  Hatchable''s developer surface includes sandbox, pricing, getting-started guide, documentation, and 10 more developer resources.'
plans:
- name: Hatchable Plans Pricing
  plan_count: 3
  slug: hatchable-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Hatchable API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: hatchable-com-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.64
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hatchable-com/hatchable-com-2026-12-08T213951.png
security:
- kind: domain-security
  name: Hatchable Domain Security
  slug: hatchable-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hatchable-com
tags:
- AI App Builder
- Low-Code
- Web Hosting
- Database
- No-Code
- Developer Tools
website: https://hatchable.com/
---
