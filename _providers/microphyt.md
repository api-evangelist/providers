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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Microphyt services (no public spec discovered)
  name: Microphyt API
  slug: microphyt-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://microphyt.eu/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://microphyt.eu/fr/politique-de-confidentialite-fr-translation/
- group: company
  title: ''
  type: Newsroom
  url: https://microphyt.eu/category/news/
- group: other
  href: https://artifacts.apis.io/microphyt/hosts/microphyt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/microphyt-hosts.yml
- group: auth
  href: https://artifacts.apis.io/microphyt/security/microphyt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microphyt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://microphyt.eu
coverage:
  checked: '2026-12-19'
  detail: Tried common OpenAPI URLs on api.microphyt.eu, all returned no content
  evidence:
  - status: 0
    url: https://api.microphyt.eu/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: 'Microphyt is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://microphyt.eu/wp-content/uploads/2020/08/2007.jpg
layout: provider
modified: '2026-12-16'
name: Microphyt
nav: Providers
network: true
overview: Microphyt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition, Beauty, Microalgae, Natural Ingredients, and Life Sciences.
random_paper: 31
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Microphyt Domain Security
  slug: microphyt-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: microphyt
tags:
- Nutrition
- Beauty
- Microalgae
- Natural Ingredients
- Life Sciences
- Bio‑processes
website: https://microphyt.eu
---
