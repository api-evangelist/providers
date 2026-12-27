---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/buildingeye/plans/buildingeye-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buildingeye-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/buildingeye/llms/buildingeye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buildingeye-llms.txt
- group: other
  href: https://artifacts.apis.io/buildingeye/hosts/buildingeye-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildingeye-hosts.yml
- group: other
  href: https://artifacts.apis.io/buildingeye/vendors/buildingeye-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildingeye-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://agencycounter.com/support
- group: auth
  title: ''
  type: Security
  url: https://agencycounter.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://agencycounter.com/pricing
- group: auth
  href: https://artifacts.apis.io/buildingeye/security/buildingeye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildingeye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agencycounter.com/
coverage:
  checked: '2026-11-15'
  detail: AgencyCounter provides pricing and security pages but no publicly available OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://agencycounter.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: AgencyCounter provides a GovTech platform that makes permits, planning, code, public works, inspections, and GIS data accessible to residents, professionals, and council members. The solution offers read‑only access to source systems, multilingual support, and rapid deployment within four weeks, without requiring new systems or extensive training.
image: https://vibe.filesafe.space/1789499784764782747/assets/5b7df458-50de-41fb-8efb-5748ea702fd3.png
layout: provider
modified: '2026-11-15'
name: AgencyCounter
nav: Providers
network: true
overview: 'AgencyCounter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include GovTech, Public Data, Accessibility, GIS, and Permitting.


  AgencyCounter''s developer surface includes support, pricing, and 7 more developer resources.'
plans:
- name: AgencyCounter Plans Pricing
  plan_count: 1
  slug: buildingeye-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.16
      facet: regulatory
      mean: 13.3
      score: 5.6
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AgencyCounter Domain Security
  slug: buildingeye-domain-security
  summary_line: TLSv1.3 · DMARC
slug: buildingeye
tags:
- GovTech
- Public Data
- Accessibility
- GIS
- Permitting
- Agency Counter
website: https://agencycounter.com/
---
