---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Postpone Agentic Access
  operation_count: 11
  slug: postpone-app-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- baseURL: https://help.postpone.app
  baseurl_source: declared
  description: Machine-readable indexes and agent metadata.
  name: Postpone Discovery API
  slug: postpone-app-discovery-api
- baseURL: https://help.postpone.app
  baseurl_source: declared
  description: Pages as Markdown.
  name: Postpone Documentation API
  slug: postpone-app-documentation-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/postpone-app/agentic-access/postpone-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postpone-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/postpone-app/rate-limits/postpone-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postpone-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/postpone-app/rules/postpone-app-rules.yml
  title: ''
  type: Spectral
  url: rules/postpone-app-rules.yml
- group: design
  href: https://artifacts.apis.io/postpone-app/json-ld/postpone-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postpone-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/postpone-app/vocabulary/postpone-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postpone-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postpone-app/data-model/postpone-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postpone-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/postpone-app/authentication/postpone-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postpone-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/postpone-app/errors/postpone-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postpone-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postpone-app/conformance/postpone-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postpone-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postpone-app/llms/postpone-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postpone-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/postpone-app/well-known/postpone-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postpone-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/postpone-app/hosts/postpone-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postpone-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/postpone-app/vendors/postpone-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postpone-app-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.postpone.app/
- group: auth
  href: https://artifacts.apis.io/postpone-app/security/postpone-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postpone-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postpone.app/
- group: docs
  title: ''
  type: Documentation
  url: https://help.postpone.app/
- group: docs
  title: ''
  type: APIReference
  url: https://www.postpone.app/features/social-media-api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.postpone.app/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.postpone.app/blog
created: '2026-11-21'
description: Postpone provides a social media scheduling platform for content creators, agencies, and brands. It supports scheduling across 13 platforms, AI‑generated content, a unified social inbox, analytics, and team collaboration. Users can automate posting via Zapier or custom API integrations, enabling streamlined content planning and publishing at scale.
image: https://www.postpone.app/images/og-image.jpg
json_schemas:
- name: Linkset
  property_count: 1
  slug: postpone-app-linkset
jsonld:
- class_count: 1
  name: Postpone App Context
  property_count: 1
  slug: postpone-app-context
layout: provider
modified: '2026-11-21'
name: Postpone
nav: Providers
network: true
overview: 'Postpone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and Documentation API. Tagged areas include Social Media, Scheduling, Artificial Intelligence, Collaboration, and Marketing.


  The Postpone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Postpone''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 15 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 2
  name: Postpone Rate Limits
  slug: postpone-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Postpone API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: postpone-app-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.76
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 51.2
    discoverability: 83.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Postpone Authentication
  slug: postpone-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Postpone Domain Security
  slug: postpone-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postpone-app
tags:
- Social Media
- Scheduling
- Artificial Intelligence
- Collaboration
- Marketing
website: https://postpone.app/
---
