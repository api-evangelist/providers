---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/machine26/well-known/machine26-datadrivenaec-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/machine26-datadrivenaec-security.txt
- group: agent
  href: https://artifacts.apis.io/machine26/well-known/machine26-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/machine26-well-known.yml
- group: other
  href: https://artifacts.apis.io/machine26/hosts/machine26-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/machine26-hosts.yml
- group: other
  href: https://artifacts.apis.io/machine26/vendors/machine26-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/machine26-vendors.yml
- group: auth
  href: https://artifacts.apis.io/machine26/security/machine26-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machine26-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.machine26.com/
- group: start
  title: ''
  type: Login
  url: https://app.machine26.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.machine26.com/register
- group: operate
  title: ''
  type: Support
  url: https://www.machine26.com/contact
- group: company
  title: ''
  type: About
  url: https://www.machine26.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.machine26.com/careers
- group: other
  title: ''
  type: Imprint
  url: https://www.machine26.com/imprint
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.machine26.com/privacy-policy
created: '2026-12-23'
description: Machine26 GmbH is a Berlin-based, Y Combinator-backed company that builds a digital re-selling tool for used construction equipment. Equipment owners such as construction firms tender machines and scaffolding to their own buyer group or to Machine26's verified buyer network, choose between bidding methods, and decide freely whether to accept a binding purchase bid; the M26 Inspection App lets workshop staff document machine condition digitally. The company also runs a dealer partner programme. No public developer API or documentation is published on its site.
image: https://cdn.prod.website-files.com/615d64d6785313adf073942f/62554ad0e3c0dfa0f50e6b6d_open-graph-image-1200x630.jpg
layout: provider
modified: '2026-12-23'
name: Machine26
nav: Providers
network: true
overview: 'Machine26 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction Equipment, Used Equipment, Marketplace, and Auctions.


  Machine26''s developer surface includes signup flow, support, and 11 more developer resources.'
plans:
- name: Machine26 Plans Pricing
  plan_count: 0
  slug: machine26-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Machine26 Domain Security
  slug: machine26-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: machine26
tags:
- Company
- Construction Equipment
- Used Equipment
- Marketplace
- Auctions
- Reselling
- Construction
website: https://www.machine26.com/
---
