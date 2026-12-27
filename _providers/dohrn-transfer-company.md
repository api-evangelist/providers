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
  href: https://artifacts.apis.io/dohrn-transfer-company/hosts/dohrn-transfer-company-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dohrn-transfer-company-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dohrn.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.dohrn.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dohrn.com/privacy
- group: auth
  href: https://artifacts.apis.io/dohrn-transfer-company/security/dohrn-transfer-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dohrn-transfer-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dohrn.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.dohrn.com
  reason: no-developer-program
  state: none
created: '2026-11-29'
description: Dohrn Transfer Company is a transportation and logistics provider offering a comprehensive suite of services including shipping, warehousing, cross‑dock consolidation, dedicated fleet management, and technology‑driven solutions such as electronic bill of lading, API and EDI integrations. The company emphasizes safety, continuous improvement, and customer‑focused experiences, serving a wide range of industries across the United States and Canada.
layout: provider
modified: '2026-11-29'
name: Dohrn Transfer Company
nav: Providers
network: true
overview: 'Dohrn Transfer Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Logistics, and Shipping.


  Dohrn Transfer Company''s developer surface includes signup flow and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dohrn Transfer Company Domain Security
  slug: dohrn-transfer-company-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: dohrn-transfer-company
tags:
- Company
- Transportation
- Logistics
- Shipping
website: https://www.dohrn.com
---
