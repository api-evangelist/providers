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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Dibatto Agentic Access
  operation_count: 9
  slug: dibatto-com-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://dibatto.com/api
  baseurl_source: declared
  description: The Episodes API from Dibatto — 4 operation(s) for episodes.
  name: Dibatto Episodes API
  slug: dibatto-com-episodes-api
- baseURL: https://dibatto.com/api
  baseurl_source: declared
  description: The Shows API from Dibatto — 3 operation(s) for shows.
  name: Dibatto Shows API
  slug: dibatto-com-shows-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/dibatto-com/capabilities/dibatto-com-capability-edges.yml
  title: Dibatto Business Capability Map
  type: CapabilityMap
  url: capabilities/dibatto-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dibatto-com/agentic-access/dibatto-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dibatto-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dibatto-com/rate-limits/dibatto-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dibatto-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dibatto-com/plans/dibatto-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dibatto-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dibatto-com/rules/dibatto-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dibatto-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dibatto-com/json-ld/dibatto-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dibatto-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/dibatto-com/vocabulary/dibatto-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dibatto-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dibatto-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dibatto-com/data-model/dibatto-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dibatto-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/dibatto-com/conventions/dibatto-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dibatto-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/dibatto-com/lifecycle/dibatto-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dibatto-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dibatto-com/lifecycle/dibatto-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dibatto-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dibatto-com/errors/dibatto-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dibatto-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dibatto-com/errors/dibatto-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dibatto-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dibatto-com/conformance/dibatto-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dibatto-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/dibatto-com/overlays/dibatto-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dibatto-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dibatto-com/llms/dibatto-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dibatto-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dibatto-com/well-known/dibatto-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dibatto-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dibatto-com/hosts/dibatto-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dibatto-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dibatto-com/vendors/dibatto-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dibatto-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/johnarndt
- group: auth
  href: https://artifacts.apis.io/dibatto-com/authentication/dibatto-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dibatto-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dibatto-com/security/dibatto-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dibatto-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dibatto.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dibatto.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dibatto.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://dibatto.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dibatto.com/app
- group: company
  title: ''
  type: About
  url: https://dibatto.com/about
- group: agent
  title: ''
  type: LLMsTxt
  url: https://dibatto.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dibatto.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dibatto.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/dibatto-com/terms/dibatto-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dibatto-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dibatto-com/privacy/dibatto-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dibatto-com-privacy-policy.yml
created: '2026-11-05'
description: Dibatto is a recording studio for argument podcasts, operated by Soxoa LLC. Hosts build an interruptible AI co-host with its own voice, stance and personality, Dibatto researches the host's beat into a daily or weekly news rundown, the host records the argument live using full-duplex voice, and the wrap produces a transcript, chapters, show notes, titles, quotes and a coaching card, then a public episode page and podcast RSS feed. It publishes a Studio API (OpenAPI) and a gated MCP server for developers.
finops:
- has_sources: true
  method: derived
  name: Dibatto Finops
  primary_unit: subscription
  service_category: ''
  slug: dibatto-com-finops
  template: false
image: https://dibatto.com/og.png
json_schemas:
- name: EpisodeDeskResponse
  property_count: 7
  slug: dibatto-com-episode-desk-response
- name: EpisodeListResponse
  property_count: 2
  slug: dibatto-com-episode-list-response
- name: EpisodeResponse
  property_count: 1
  slug: dibatto-com-episode-response
- name: RundownResponse
  property_count: 1
  slug: dibatto-com-rundown-response
- name: ShowResponse
  property_count: 1
  slug: dibatto-com-show-response
- name: ShowsResponse
  property_count: 1
  slug: dibatto-com-shows-response
jsonld:
- class_count: 11
  name: Dibatto Com Context
  property_count: 21
  slug: dibatto-com-context
layout: provider
modified: '2026-11-05'
name: Dibatto
nav: Providers
network: true
overview: 'Dibatto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Episodes API and Shows API. Tagged areas include Company, Podcasts, Artificial Intelligence, Voice, and Audio.


  The Dibatto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dibatto''s developer surface includes authentication, documentation, pricing, and 31 more developer resources.'
plans:
- name: Dibatto Plans Pricing
  plan_count: 4
  slug: dibatto-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 6
  name: Dibatto Rate Limits
  slug: dibatto-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Dibatto API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: dibatto-com-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.78
  coverage:
    artifact_dirs: 35
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dibatto Authentication
  slug: dibatto-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dibatto Domain Security
  slug: dibatto-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: dibatto-prepare-episode
  slug: dibatto-com-prepare-episode
  url: https://artifacts.apis.io/dibatto-com/skills/dibatto-com-prepare-episode.md
- name: dibatto-review-episode
  slug: dibatto-com-review-episode
  url: https://artifacts.apis.io/dibatto-com/skills/dibatto-com-review-episode.md
slug: dibatto-com
tags:
- Company
- Podcasts
- Artificial Intelligence
- Voice
- Audio
- Content Creation
- MCP
website: https://dibatto.com/
---
