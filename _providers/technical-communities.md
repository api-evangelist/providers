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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/technical-communities/hosts/technical-communities-hosts.yml
  title: ''
  type: Hosts
  url: hosts/technical-communities-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.technicalcommunities.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.technicalcommunities.com/index.php/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.technicalcommunities.com/index.php/management/
- group: auth
  href: https://artifacts.apis.io/technical-communities/security/technical-communities-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/technical-communities-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.technicalcommunities.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 202
    url: https://www.technicalcommunities.com
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: Technical Communities connects technology vendors with vetted buyers through a comprehensive reseller and distribution network, offering marketing services, lead generation, and GSA contract management. Through its portfolio companies, it provides end‑to‑end sales enablement, fulfillment, and distribution for both commercial and public sector markets, leveraging proprietary data analysis technology and decades of industry experience.
image: https://www.technicalcommunities.com/wp-content/uploads/2014/07/tci_144.png
layout: provider
modified: '2026-10-26'
name: Technical Communities
nav: Providers
network: true
overview: Technical Communities is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reseller, Marketing, GSA, and Distribution.
random_paper: 21
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Technical Communities Domain Security
  slug: technical-communities-domain-security
  summary_line: TLSv1.2 · DMARC
slug: technical-communities
tags:
- Company
- Reseller
- Marketing
- GSA
- Distribution
website: https://www.technicalcommunities.com
---
