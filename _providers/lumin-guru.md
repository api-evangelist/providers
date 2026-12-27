---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.lumin.guru
  baseurl_source: declared
  description: 'Lumin API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Lumin API
  slug: lumin-guru-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/lumin-guru/rate-limits/lumin-guru-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lumin-guru-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lumin-guru/plans/lumin-guru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumin-guru-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lumin-guru/rules/lumin-guru-rules.yml
  title: ''
  type: Spectral
  url: rules/lumin-guru-rules.yml
- group: design
  href: https://artifacts.apis.io/lumin-guru/vocabulary/lumin-guru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumin-guru-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/lumin-guru/authentication/lumin-guru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumin-guru-authentication.yml
- group: design
  href: https://artifacts.apis.io/lumin-guru/conformance/lumin-guru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumin-guru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumin-guru/llms/lumin-guru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumin-guru-llms.txt
- group: agent
  href: https://artifacts.apis.io/lumin-guru/well-known/lumin-guru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumin-guru-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumin-guru/hosts/lumin-guru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumin-guru-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumin-guru/vendors/lumin-guru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumin-guru-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lumin.guru/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lumin.guru/build/reference/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lumin.guru/build/quickstart
- group: auth
  href: https://artifacts.apis.io/lumin-guru/security/lumin-guru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumin-guru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumin.guru/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lumin.guru/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lumin.guru/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://lumin.guru/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumin.guru/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumin.guru/legal/privacy
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation.
  evidence:
  - status: 404
    url: https://api.lumin.guru/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Lumin provides a calculation and trust layer for astrology agents, exposing a Multi‑Tool Compute Protocol (MCP) that runs astronomical calculations, rule‑based astrology logic, and detailed provenance for each result. It offers developers API keys to integrate astrology tools into AI agents like Claude, enabling transparent, reproducible readings with citations to source texts.
image: https://lumin.guru/opengraph-image.png?opengraph-image.1qm1bz-96dtcw.png
layout: provider
modified: '2026-11-17'
name: Lumin
nav: Providers
network: true
overview: 'Lumin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Artificial Intelligence, Compute, MCP, and Trust.


  The Lumin catalog on APIs.io includes 1 Spectral governance ruleset.


  Lumin''s developer surface includes authentication, changelog, API reference, getting-started guide, documentation, pricing, and 14 more developer resources.'
plans:
- name: Lumin Plans Pricing
  plan_count: 6
  slug: lumin-guru-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Lumin Rate Limits
  slug: lumin-guru-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Lumin API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: lumin-guru-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 37.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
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
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lumin-guru/lumin-guru-2026-12-08T225530.png
security:
- kind: authentication
  name: Lumin Authentication
  slug: lumin-guru-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lumin Domain Security
  slug: lumin-guru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lumin-guru
tags:
- Astrology
- Artificial Intelligence
- Compute
- MCP
- Trust
website: https://lumin.guru/
---
