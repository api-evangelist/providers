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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/macromoltek/hosts/macromoltek-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/macromoltek-hosts.yml
- group: other
  href: https://artifacts.apis.io/macromoltek/vendors/macromoltek-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/macromoltek-vendors.yml
- group: auth
  href: https://artifacts.apis.io/macromoltek/security/macromoltek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macromoltek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.macromoltek.com
created: '2026-12-23'
description: Macromoltek is a Y Combinator-backed biotech company that uses computational modeling and artificial intelligence to design and engineer therapeutic antibodies. It offers AI-driven antibody discovery, computational structure modeling (epitope mapping, developability assessment, structural optimization) and custom antibody engineering partnerships for biotech and pharmaceutical companies. Its website does not advertise a public developer API, documentation or SDKs.
image: https://www.macromoltek.com/hubfs/ColorLogo_450ppi.png
layout: provider
modified: '2026-12-23'
name: Macromoltek
nav: Providers
network: true
overview: Macromoltek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Antibody Design, Artificial Intelligence, and Computational Biology.
plans:
- name: Macromoltek Plans Pricing
  plan_count: 0
  slug: macromoltek-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Macromoltek Rate Limits
  slug: macromoltek-rate-limits
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Macromoltek Domain Security
  slug: macromoltek-domain-security
  summary_line: TLSv1.3 · HSTS
slug: macromoltek
tags:
- Company
- Biotechnology
- Antibody Design
- Artificial Intelligence
- Computational Biology
- Drug Discovery
- Life Sciences
website: https://www.macromoltek.com
---
