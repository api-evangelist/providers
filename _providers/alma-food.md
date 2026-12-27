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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Alma Agentic Access
  operation_count: 7
  slug: alma-food-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://www.alma.food
  baseurl_source: declared
  conformant_ops: 0
  description: Public files agents should fetch first
  name: Alma Discovery API
  slug: alma-food-discovery-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/alma-food/agentic-access/alma-food-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alma-food-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/alma-food/rules/alma-food-rules.yml
  title: ''
  type: Spectral
  url: rules/alma-food-rules.yml
- group: design
  href: https://artifacts.apis.io/alma-food/vocabulary/alma-food-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alma-food-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/alma-food/conformance/alma-food-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alma-food-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alma-food/llms/alma-food-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alma-food-llms.txt
- group: agent
  href: https://artifacts.apis.io/alma-food/well-known/alma-food-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alma-food-well-known.yml
- group: other
  href: https://artifacts.apis.io/alma-food/hosts/alma-food-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alma-food-hosts.yml
- group: other
  href: https://artifacts.apis.io/alma-food/vendors/alma-food-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alma-food-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.alma.food/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.alma.food/developers
- group: auth
  href: https://artifacts.apis.io/alma-food/scopes/alma-food-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alma-food-scopes.yml
- group: auth
  href: https://artifacts.apis.io/alma-food/authentication/alma-food-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alma-food-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alma-food/security/alma-food-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alma-food-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alma.food/
- group: docs
  title: ''
  type: Documentation
  url: https://www.alma.food/help
- group: operate
  title: ''
  type: Support
  url: https://www.alma.food/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alma.food/privacy-and-terms
- group: other
  href: https://artifacts.apis.io/alma-food/privacy/alma-food-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alma-food-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://alma.food/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.alma.food/.well-known/agent-skills/index.json
created: '2026-11-01'
description: Alma is an AI‑powered nutrition coach and food tracking platform that helps users understand the impact of every meal on their health goals. The service offers personalized meal logging, goal‑based recommendations, and a conversational interface that answers nutrition questions. Alma provides plans for weight loss, muscle building, sport performance, and overall health, integrating with health data and offering insights through its web and mobile apps.
image: https://www.alma.food/og-image.jpg
layout: provider
modified: '2026-11-01'
name: Alma
nav: Providers
network: true
overview: 'Alma publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Discovery API. Tagged areas include Nutrition, Artificial Intelligence, Health, Food Tracking, and Personalization.


  The Alma catalog on APIs.io includes 1 Spectral governance ruleset.


  Alma''s developer surface includes engineering blog, API reference, authentication, documentation, support, and 15 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Alma API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: alma-food-rules
scopes:
- name: Alma Scopes
  scope_count: 2
  slug: alma-food-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    base: 34.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.24
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 49.3
    developer_ergonomics: 41.2
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/alma-food/alma-food-2026-12-08T192008.png
security:
- kind: authentication
  name: Alma Authentication
  slug: alma-food-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Alma Domain Security
  slug: alma-food-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alma-food
tags:
- Nutrition
- Artificial Intelligence
- Health
- Food Tracking
- Personalization
- Company
website: https://alma.food/
---
