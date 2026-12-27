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
  href: https://artifacts.apis.io/nubis-inc-com/hosts/nubis-inc-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nubis-inc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nubis-inc-com/vendors/nubis-inc-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nubis-inc-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nubis-inc-com/security/nubis-inc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nubis-inc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nubis-inc.com
coverage:
  checked: '2026-12-23'
  detail: Nubis Communications built co-packaged optics and active copper cable hardware and was acquired by Ciena (announced 2025-09-22); every path on nubis-inc.com, including /openapi.json, 301s to a Ciena product page, api.nubis-inc.com does not resolve, and no API docs, developer portal or machine-readable contract exists.
  evidence:
  - status: 301
    url: https://nubis-inc.com/
  - status: 301
    url: https://nubis-inc.com/openapi.json
  - status: 403
    url: https://www.ciena.com/products/interconnects/optics-for-co-packaged-applications
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Nubis Communications (Nubis Inc.) is a New Jersey optical and electrical interconnect company founded in 2020 by former Nokia Bell Labs researcher Peter Winzer, backed by Matrix Partners. It built co-packaged and near-packaged optics (CPO/NPO) modules and active copper cables for AI data center workloads. Ciena announced its acquisition of Nubis on September 22, 2025 for $270 million in cash; nubis-inc.com now redirects to a Ciena product page. No public API is known.
layout: provider
modified: '2026-12-23'
name: Nubis Communications
nav: Providers
network: true
overview: Nubis Communications is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Optical Interconnect, Co-Packaged Optics, Data Center, and Semiconductors.
random_paper: 28
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nubis Communications Domain Security
  slug: nubis-inc-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: nubis-inc-com
tags:
- Company
- Optical Interconnect
- Co-Packaged Optics
- Data Center
- Semiconductors
- Acquired
website: https://nubis-inc.com
---
