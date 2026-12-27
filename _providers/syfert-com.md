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
  href: https://artifacts.apis.io/syfert-com/llms/syfert-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syfert-com-llms.txt
- group: other
  href: https://artifacts.apis.io/syfert-com/hosts/syfert-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syfert-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/syfert-com/vendors/syfert-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/syfert-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/syfert-com/security/syfert-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syfert-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syfert.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syfert.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syfert.com/terms
coverage:
  checked: '2026-11-26'
  detail: No public API documentation or machine‑readable contract was found on syfert.com or api.syfert.com.
  evidence:
  - status: 0
    url: https://api.syfert.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Syfert provides free access to case law, statutes, and citation checking tools for legal research. The platform aggregates millions of court opinions, statutes, and regulations across U.S. federal and state jurisdictions, offering searchable databases, AI‑assisted queries, and tools for brief checking, jury selection, and legal document preparation. Founded in 2010, Syfert aims to democratize legal information by making comprehensive legal resources openly available to attorneys, scholars, and the public.
layout: provider
modified: '2026-11-26'
name: Syfert
nav: Providers
network: true
overview: Syfert is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Research, Open Data, Artificial Intelligence, and Free.
random_paper: 33
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.09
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Syfert Domain Security
  slug: syfert-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: syfert-com
tags:
- Legal Tech
- Research
- Open Data
- Artificial Intelligence
- Free
website: https://syfert.com/
---
