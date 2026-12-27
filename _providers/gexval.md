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
  href: https://artifacts.apis.io/gexval/hosts/gexval-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gexval-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://gexval.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://gexval.com/en/our-company/team/
- group: auth
  href: https://artifacts.apis.io/gexval/security/gexval-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gexval-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gexval.com
coverage:
  checked: '2026-12-02'
  detail: The provider's website returns HTML but no machine‑readable API specification or documentation.
  evidence:
  - status: 200
    url: https://gexval.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: 'Gexval is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-02'
name: Gexval
nav: Providers
network: true
overview: Gexval is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Orphan Diseases, Intractable Diseases, and AI Drug Repurposing.
random_paper: 7
score:
  band: minimal
  composite: 0.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 3.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 30.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gexval/gexval-2026-12-08T212255.png
security:
- kind: domain-security
  name: Gexval Domain Security
  slug: gexval-domain-security
  summary_line: TLSv1.3
slug: gexval
tags:
- Pharmaceuticals
- Orphan Diseases
- Intractable Diseases
- AI Drug Repurposing
website: https://gexval.com
---
