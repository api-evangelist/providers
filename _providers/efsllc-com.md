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
api_count: 1
apis:
- description: Provides fleet payment solutions and card management as part of WEX Inc.
  name: Fleet Payments API
  slug: fleet-payments-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/efsllc-com/conformance/efsllc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/efsllc-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/efsllc-com/hosts/efsllc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/efsllc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/efsllc-com/vendors/efsllc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/efsllc-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/efsllc-com/security/efsllc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/efsllc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://efsllc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.efsllc.com/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.efsllc.com/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.efsllc.com/pdf/efs_mobile_terms.pdf
- group: operate
  title: ''
  type: Contact
  url: https://www.efsllc.com/contact-us/
coverage:
  checked: '2026-11-15'
  detail: The only OpenAPI document found (https://emgr-otr.efsllc.com/swagger/v1/swagger.json) describes an unrelated "OWI Mod Auth" service, not EFS fleet payments.
  evidence:
  - status: 200
    url: https://emgr-otr.efsllc.com/swagger/v1/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: EFS provides fleet payment solutions as part of WEX Inc., offering a range of fleet cards, digital payment tools, and vendor payment services for mid to large enterprise fleets. Their offerings include the Fleet One EDGE Card, EFS Fleet Mastercard, and specialized solutions like CrossRoads Freight Card, helping businesses manage fuel, driver expenses, and vendor payments efficiently.
layout: provider
modified: '2026-11-15'
name: EFS
nav: Providers
network: true
overview: 'EFS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fleet Payments, WEX, Card Solutions, and Digital Payments.


  EFS''s developer surface includes documentation and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EFS Domain Security
  slug: efsllc-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: efsllc-com
tags:
- Company
- Fleet Payments
- WEX
- Card Solutions
- Digital Payments
website: https://efsllc.com/
---
