---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only public API for movie and series rankings.
  name: goodrecmovies API
  slug: goodrecmovies-api
- baseURL: https://goodrecmovies.com
  baseurl_source: declared
  description: 'Read-only access to the goodrecmovies ranking (only the good stuff, zero filler). Versioning policy: the current version is served at /api/*; breaking changes move to /api/v2/* with this spec updated '
  name: goodrecmovies public API API
  slug: goodrecmovies-public-api-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/goodrecmovies-com/rate-limits/goodrecmovies-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goodrecmovies-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/goodrecmovies-com/plans/goodrecmovies-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodrecmovies-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/goodrecmovies-com/rules/goodrecmovies-com-rules.yml
  title: ''
  type: Spectral
  url: rules/goodrecmovies-com-rules.yml
- group: design
  href: https://artifacts.apis.io/goodrecmovies-com/json-ld/goodrecmovies-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goodrecmovies-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/goodrecmovies-com/vocabulary/goodrecmovies-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goodrecmovies-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/goodrecmovies-com/data-model/goodrecmovies-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goodrecmovies-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/goodrecmovies-com/cli/goodrecmovies-com-cli.yml
  title: ''
  type: CLI
  url: cli/goodrecmovies-com-cli.yml
- group: design
  href: https://artifacts.apis.io/goodrecmovies-com/conventions/goodrecmovies-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/goodrecmovies-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/goodrecmovies-com/conventions/goodrecmovies-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goodrecmovies-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/goodrecmovies-com/authentication/goodrecmovies-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goodrecmovies-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/goodrecmovies-com/errors/goodrecmovies-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goodrecmovies-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goodrecmovies-com/conformance/goodrecmovies-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goodrecmovies-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/goodrecmovies-com/llms/goodrecmovies-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodrecmovies-com-llms.txt
- group: other
  href: https://artifacts.apis.io/goodrecmovies-com/a2a/goodrecmovies-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/goodrecmovies-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/goodrecmovies-com/well-known/goodrecmovies-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodrecmovies-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodrecmovies-com/hosts/goodrecmovies-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodrecmovies-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodrecmovies-com/vendors/goodrecmovies-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodrecmovies-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodrecmovies.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goodrecmovies.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://goodrecmovies.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0xm0w
- group: company
  title: ''
  type: Blog
  url: https://goodrecmovies.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://goodrecmovies.com/docs
- group: auth
  href: https://artifacts.apis.io/goodrecmovies-com/security/goodrecmovies-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodrecmovies-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodrecmovies.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://goodrecmovies.com/.well-known/agent-skills/index.json
created: '2026-11-10'
description: goodrecmovies is a free public service that ranks movies and TV series worth watching. It offers a curated list of titles with zero filler, no ads, and no account required. The platform provides recommendations based on a tier system and aims to help users quickly find their next watch.
image: https://goodrecmovies.com/opengraph-image?f5884882ad1b1ffa
jsonld:
- class_count: 1
  name: Goodrecmovies Com Context
  property_count: 1
  slug: goodrecmovies-com-context
layout: provider
modified: '2026-11-10'
name: goodrecmovies
nav: Providers
network: true
overview: 'goodrecmovies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including public API API, and 1 more. Tagged areas include Movies, Entertainment, Recommendations, and Free.


  The goodrecmovies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  goodrecmovies'' developer surface includes CLI, authentication, pricing, engineering blog, API reference, and 21 more developer resources.'
plans:
- name: goodrecmovies Plans Pricing
  plan_count: 6
  slug: goodrecmovies-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: goodrecmovies Rate Limits
  slug: goodrecmovies-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: goodrecmovies API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: goodrecmovies-com-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.05
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 56.4
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goodrecmovies-com/goodrecmovies-com-2026-12-08T212909.png
security:
- kind: authentication
  name: goodrecmovies Authentication
  slug: goodrecmovies-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: goodrecmovies Domain Security
  slug: goodrecmovies-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: goodrecmovies-com
tags:
- Movies
- Entertainment
- Recommendations
- Free
website: https://goodrecmovies.com/
---
