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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/plainrecords-com/security/plainrecords-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/plainrecords-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/plainrecords-com/llms/plainrecords-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plainrecords-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/plainrecords-com/well-known/plainrecords-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plainrecords-com-security.txt
- group: agent
  href: https://artifacts.apis.io/plainrecords-com/well-known/plainrecords-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plainrecords-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/plainrecords-com/hosts/plainrecords-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plainrecords-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plainrecords-com/vendors/plainrecords-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plainrecords-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plainrecords-com/security/plainrecords-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plainrecords-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plainrecords-com/security/plainrecords-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plainrecords-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plainrecords.com/
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API or documentation hosts.
  evidence:
  - status: 404
    url: https://api.plainrecords.com/openapi.json
  - status: 404
    url: https://plainrecords.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PlainRecords aggregates public safety recall data for brands, products, vehicles, food, medicine, and more, sourced from U.S. government agencies such as FDA, CPSC, NHTSA, USDA, and EPA. The site provides independent, AI‑enhanced summaries, statistics, and searchable records, offering alerts via email and a privacy‑focused approach. It is not affiliated with any government agency or brand, and it aims to make recall information accessible to the public.
layout: provider
modified: '2026-11-21'
name: PlainRecords
nav: Providers
network: true
overview: PlainRecords is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Safety, Data, Government, Recall, and Public.
random_paper: 10
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 13.3
      score: 14.4
      weight: 0.15
    base: 7.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlainRecords Domain Security
  slug: plainrecords-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PlainRecords Vulnerability Disclosure
  slug: plainrecords-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: plainrecords-com
tags:
- Safety
- Data
- Government
- Recall
- Public
website: https://plainrecords.com/
---
