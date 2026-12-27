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
  href: https://artifacts.apis.io/hcltechsw/llms/hcltechsw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hcltechsw-llms.txt
- group: other
  href: https://artifacts.apis.io/hcltechsw/hosts/hcltechsw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hcltechsw-hosts.yml
- group: other
  href: https://artifacts.apis.io/hcltechsw/vendors/hcltechsw-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hcltechsw-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hcltech.com/
- group: auth
  href: https://artifacts.apis.io/hcltechsw/security/hcltechsw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hcltechsw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hcltech.com/
coverage:
  checked: '2026-10-20'
  detail: Developer portal at https://dev.hcltech.com/ provides no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract files.
  evidence:
  - status: 200
    url: https://dev.hcltech.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-20'
description: HCL Technologies (HCL) is a global technology company founded in 1976, offering a broad portfolio of software, services, and solutions across AI, cloud, digital engineering, and enterprise IT. It serves enterprises worldwide with platforms such as HCL Software, HCLTech, and industry‑specific offerings, emphasizing innovation, digital transformation, and human‑centered technology.
image: https://hcltech.imgix.net/sites/default/files/rich-snippet/facebook/2024-02/Home-facebook.png
layout: provider
modified: '2026-10-20'
name: HCL Technologies
nav: Providers
network: true
overview: 'HCL Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Software, Cloud, and Artificial Intelligence.


  HCL Technologies'' developer surface includes documentation and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.75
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hcltechsw/hcltechsw-2026-11-03T133335.png
security:
- kind: domain-security
  name: HCL Technologies Domain Security
  slug: hcltechsw-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: hcltechsw
tags:
- Company
- Technology
- Software
- Cloud
- Artificial Intelligence
- Enterprise
website: https://www.hcltech.com/
---
