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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/amspecgroup/well-known/amspecgroup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amspecgroup-well-known.yml
- group: other
  href: https://artifacts.apis.io/amspecgroup/hosts/amspecgroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amspecgroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/amspecgroup/vendors/amspecgroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amspecgroup-vendors.yml
- group: auth
  href: https://artifacts.apis.io/amspecgroup/security/amspecgroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amspecgroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amspecgroup.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.amspecgroup.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.amspecgroup.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amspecgroup.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amspecgroup.com/privacy-notice/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amspec-group/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UChs5rdQ4vhZp8zI4zlMaygA
created: '2026-12-09'
description: AmSpec Group (AmSpec) is a testing, inspection and certification (TIC) services company that delivers testing, inspection and certification worldwide for the energy, agriculture and food, chemicals, metals, infrastructure, consumer products and sustainability sectors, including crude oil, fuels and biofuels inspection, laboratory testing, environmental testing, and business assurance services such as GHG verification, ISCC certification, EUDR compliance and CBAM readiness. Its public website and blog publish services, sector and news information; no public developer API, documentation portal or machine-readable API contract is advertised on its site.
image: https://www.amspecgroup.com/wp-content/uploads/2023/02/Default-Social-Share-Image-Updated-Red.webp
layout: provider
modified: '2026-12-09'
name: AmSpec Group
nav: Providers
network: true
overview: 'AmSpec Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Testing, Inspection, Certification, and Laboratory Testing.


  AmSpec Group''s developer surface includes engineering blog, YouTube channel, and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.02
      facet: regulatory
      mean: 13.2
      score: 13.3
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AmSpec Group Domain Security
  slug: amspecgroup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: amspecgroup
tags:
- Company
- Testing
- Inspection
- Certification
- Laboratory Testing
- Energy
- Agriculture
- Sustainability
website: https://www.amspecgroup.com/
---
