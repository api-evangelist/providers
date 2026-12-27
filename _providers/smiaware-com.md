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
  href: https://artifacts.apis.io/smiaware-com/hosts/smiaware-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smiaware-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/smiaware-com/vendors/smiaware-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smiaware-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://smiaware.com/category/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smiAware
- group: auth
  href: https://artifacts.apis.io/smiaware-com/security/smiaware-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smiaware-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smiaware.com/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found despite probing API hosts.
  evidence:
  - status: 404
    url: https://api.smiaware.com/openapi.json
  - status: 200
    url: https://app.smiaware.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SMI Aware provides defensible social media and online discovery services for legal teams, corporations, insurers, and government agencies. Their platform reviews publicly available online activity across hundreds of platforms, delivering structured, auditable reports that meet evidentiary standards. Offering pay‑per‑use pricing, API integration, and compliance with SOC 2 and ISO 27050, SMI Aware helps identify claimants, witnesses, jurors, and other key individuals for litigation, investigations, and risk management.
image: https://smiaware.com/wp-content/uploads/2026/02/dave-adamson-pcTaP1i0beQ-unsplash-scaled-e1772571222967.jpg
layout: provider
modified: '2026-11-24'
name: SMI Aware
nav: Providers
network: true
overview: SMI Aware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Social Media Discovery, Litigation Support, Data Analytics, and Compliance.
random_paper: 21
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.69
  coverage:
    artifact_dirs: 8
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
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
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
  name: SMI Aware Domain Security
  slug: smiaware-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smiaware-com
tags:
- Legal Tech
- Social Media Discovery
- Litigation Support
- Data Analytics
- Compliance
website: https://smiaware.com/
---
