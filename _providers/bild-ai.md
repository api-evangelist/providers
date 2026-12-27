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
- group: other
  href: https://artifacts.apis.io/bild-ai/hosts/bild-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bild-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bild-ai/vendors/bild-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bild-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bild.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bild.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.bild.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.bild.ai/
- group: auth
  href: https://artifacts.apis.io/bild-ai/security/bild-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bild-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bild.ai
coverage:
  checked: '2026-12-11'
  detail: No public API documentation or machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.bild.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Bild AI provides AI‑powered takeoff solutions for construction estimators and distributors, enabling fast, accurate extraction of doors, frames, and hardware details from building plans. Their platform automates schedule and specification extraction, reducing manual effort and improving bid accuracy for Division 8 projects.
layout: provider
modified: '2026-12-10'
name: Bild AI
nav: Providers
network: true
overview: 'Bild AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Construction, Estimating, and Takeoff.


  Bild AI''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bild AI Domain Security
  slug: bild-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bild-ai
tags:
- Company
- Artificial Intelligence
- Construction
- Estimating
- Takeoff
website: https://www.bild.ai
---
