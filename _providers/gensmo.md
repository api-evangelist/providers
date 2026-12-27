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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: paginated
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Gensmo Agentic Access
  operation_count: 22
  slug: gensmo-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- baseURL: https://feedtool-api.gensmo.com
  baseurl_source: declared
  description: The Evaluations API from Gensmo, for evaluations.
  name: Gensmo Evaluations API
  slug: gensmo-evaluations-api
- baseURL: https://feedtool-api.gensmo.com
  baseurl_source: declared
  description: The Feeds API from Gensmo, for feeds.
  name: Gensmo Feeds API
  slug: gensmo-feeds-api
- baseURL: https://feedtool-api.gensmo.com
  baseurl_source: declared
  description: The Tasks API from Gensmo, for tasks.
  name: Gensmo Tasks API
  slug: gensmo-tasks-api
- baseURL: https://feedtool-api.gensmo.com
  baseurl_source: declared
  description: The Users API from Gensmo, for users.
  name: Gensmo Users API
  slug: gensmo-users-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/gensmo/agentic-access/gensmo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gensmo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gensmo/rules/gensmo-rules.yml
  title: ''
  type: Spectral
  url: rules/gensmo-rules.yml
- group: design
  href: https://artifacts.apis.io/gensmo/vocabulary/gensmo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gensmo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gensmo/errors/gensmo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gensmo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gensmo/conformance/gensmo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gensmo-conformance.yml
- group: other
  href: https://artifacts.apis.io/gensmo/hosts/gensmo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gensmo-hosts.yml
- group: other
  href: https://artifacts.apis.io/gensmo/vendors/gensmo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gensmo-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.gensmo.com/
- group: company
  title: ''
  type: Newsroom
  url: https://gensmo.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://gensmo.com/releases
- group: auth
  href: https://artifacts.apis.io/gensmo/security/gensmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gensmo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gensmo.com/
created: '2026-12-02'
description: Gensmo is a fashion technology company offering an AI-powered styling studio that enables users to virtually try on clothing, generate outfit suggestions, and create personalized lookbooks. Leveraging advanced generative multimodal AI models, Gensmo provides real‑time virtual try‑on, style recommendations, and product visualizations for retailers and consumers, aiming to transform the online shopping experience with seamless, AI‑driven personalization.
image: https://gimg.iminsp.com/internal_default/20251121/1a82faff-2b22-4cd6-aecd-5d0a9739f3b6.png
layout: provider
modified: '2026-12-02'
name: Gensmo
nav: Providers
network: true
overview: 'Gensmo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Evaluations API, Feeds API, Tasks API, and 1 more. Tagged areas include Company, Fashion, Artificial Intelligence, Styling, and Virtual Try-On.


  The Gensmo catalog on APIs.io includes 1 Spectral governance ruleset.


  Gensmo''s developer surface includes support, changelog, and 10 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Gensmo API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: gensmo-rules
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 43.7
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gensmo/gensmo-2026-12-08T211726.png
security:
- kind: domain-security
  name: Gensmo Domain Security
  slug: gensmo-domain-security
  summary_line: TLSv1.3
slug: gensmo
tags:
- Company
- Fashion
- Artificial Intelligence
- Styling
- Virtual Try-On
website: https://gensmo.com/
---
