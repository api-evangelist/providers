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
- group: auth
  href: https://artifacts.apis.io/code24-bv/well-known/code24-bv-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/code24-bv-support-security.txt
- group: auth
  href: https://artifacts.apis.io/code24-bv/well-known/code24-bv-support-desk-code24-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/code24-bv-support-desk-code24-nl-security.txt
- group: agent
  href: https://artifacts.apis.io/code24-bv/well-known/code24-bv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/code24-bv-well-known.yml
- group: other
  href: https://artifacts.apis.io/code24-bv/hosts/code24-bv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/code24-bv-hosts.yml
- group: other
  href: https://artifacts.apis.io/code24-bv/vendors/code24-bv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/code24-bv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/code24-bv/security/code24-bv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code24-bv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.code24.nl
- group: company
  title: ''
  type: Blog
  url: https://blog.code24.nl
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.code24.nl/privacyverklaring
- group: operate
  title: ''
  type: Support
  url: https://support.code24.nl
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.code24.nl/kwetsbaarheid-melden
coverage:
  checked: '2026-11-29'
  detail: The provider's website offers no public API documentation or developer program, and no machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.code24.nl
  reason: no-developer-program
  state: none
created: '2026-11-29'
description: Code24 BV provides an open platform for electronic patient records (EPD) and data‑driven healthcare solutions in the Netherlands. Their flexible IT offerings help care professionals streamline processes, improve data quality, and enable better patient outcomes while ensuring security and compliance. The company focuses on interoperable standards and supports healthcare organisations with consulting, implementation, and ongoing support.
image: http://static1.squarespace.com/static/62ac82df30de9f006ca4a9b6/t/62ac8cf0faeb3866543b5ef2/1655475440216/CODE24_logo.png?format=1500w
layout: provider
modified: '2026-11-29'
name: Code24 BV
nav: Providers
network: true
overview: 'Code24 BV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EPD, Clinical Data Repository, openEHR, and Value Added Reseller.


  Code24 BV''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 12.1
      score: 15.5
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Code24 BV Domain Security
  slug: code24-bv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: code24-bv
tags:
- EPD
- Clinical Data Repository
- openEHR
- Value Added Reseller
website: https://www.code24.nl
---
