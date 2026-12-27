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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/shakespeare-monologues-org/llms/shakespeare-monologues-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shakespeare-monologues-org-llms.txt
- group: other
  href: https://artifacts.apis.io/shakespeare-monologues-org/hosts/shakespeare-monologues-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shakespeare-monologues-org-hosts.yml
- group: auth
  href: https://artifacts.apis.io/shakespeare-monologues-org/security/shakespeare-monologues-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shakespeare-monologues-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shakespeare-monologues.org/
- group: start
  title: ''
  type: Login
  url: https://www.shakespeare-monologues.org/users/log-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shakespeare-monologues.org/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.shakespeare-monologues.org/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shakespeare-monologues.org/tos
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://shakespeare-monologues.org/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Making it easier to find monologues since 1997. A complete database of Shakespeare's Monologues. All of them. The monologues are organized by play, then categorized by comedy, history and tragedy. Users can browse or search, view character names, first lines, verse or prose, act, scene and line numbers, and download double‑spaced texts for printing and study. This resource supports education, performance preparation, and literary research.
image: https://www.shakespeare-monologues.org/images/OGicon.png
layout: provider
modified: '2026-11-24'
name: Shakespeare Monologues
nav: Providers
network: true
overview: 'Shakespeare Monologues is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Shakespeare, Monologues, Literature, Theater, and Education.


  Shakespeare Monologues'' developer surface includes signup flow and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shakespeare Monologues Domain Security
  slug: shakespeare-monologues-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: shakespeare-monologues-org
tags:
- Shakespeare
- Monologues
- Literature
- Theater
- Education
website: https://shakespeare-monologues.org/
---
