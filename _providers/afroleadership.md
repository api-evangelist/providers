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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/afroleadership/llms/afroleadership-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afroleadership-llms.txt
- group: other
  href: https://artifacts.apis.io/afroleadership/hosts/afroleadership-hosts.yml
  title: ''
  type: Hosts
  url: hosts/afroleadership-hosts.yml
- group: other
  href: https://artifacts.apis.io/afroleadership/vendors/afroleadership-vendors.yml
  title: ''
  type: Vendors
  url: vendors/afroleadership-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://afroleadership.org/en/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://afroleadership.org/en/news/
- group: auth
  href: https://artifacts.apis.io/afroleadership/security/afroleadership-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afroleadership-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://afroleadership.org
coverage:
  checked: '2026-10-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: host-unresolved
    url: https://api.afroleadership.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: AfroLeadership is a pan‑African non‑governmental organization based in Cameroon that combines research, civic technology, and advocacy to promote transparency, participatory democracy, and digital rights across Africa. Through community‑driven projects, data‑focused initiatives, and policy engagement, it seeks to empower citizens, strengthen institutions, and foster open governance throughout the continent.
image: https://afroleadership.org/wp-content/uploads/2026/07/a7f5eb70-b3de-4f4f-8fd0-62a143fff56f-copied-media2-scaled.jpg
layout: provider
modified: '2026-10-26'
name: AfroLeadership
nav: Providers
network: true
overview: AfroLeadership is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, NGO, Africa, Transparency, and Civic Tech.
random_paper: 1
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.3
      score: 4.8
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - cameroon
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/afroleadership/afroleadership-2026-11-03T120342.png
security:
- kind: domain-security
  name: AfroLeadership Domain Security
  slug: afroleadership-domain-security
  summary_line: TLSv1.3 · DMARC
slug: afroleadership
tags:
- Company
- NGO
- Africa
- Transparency
- Civic Tech
- Digital Rights
website: https://afroleadership.org
---
