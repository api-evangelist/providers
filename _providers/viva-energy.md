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
  href: https://artifacts.apis.io/viva-energy/well-known/viva-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viva-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/viva-energy/hosts/viva-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viva-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/viva-energy/vendors/viva-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viva-energy-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.vivaenergy.com.au/energy-hub/gas-terminal-project/register-for-project-updates-and-provide-feedback
- group: docs
  title: ''
  type: Documentation
  url: https://help.vivaenergy.com.au/
- group: auth
  href: https://artifacts.apis.io/viva-energy/security/viva-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viva-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vivaenergy.com.au/
- group: company
  title: ''
  type: Blog
  url: https://www.vivaenergy.com.au/driven
- group: operate
  title: ''
  type: Support
  url: https://help.vivaenergy.com.au/MoveHelpAndSupport/s/
- group: operate
  title: ''
  type: Contact
  url: https://www.vivaenergy.com.au/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vivaenergy.com.au/contact/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vivaenergy.com.au/contact/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/viva-energy/terms/viva-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viva-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viva-energy/privacy/viva-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viva-energy-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/viva-energy/data-license/viva-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viva-energy-data-license.yml
created: '2026-10-22'
description: Viva Energy Australia (vivaenergy.com.au) is an Australian energy company that says it supplies about a quarter of the fuel Australians need, through a network of Shell and Liberty service stations and business supply to aviation, marine, defence, mining, transport, bitumen, solvents and polymers customers. It operates the Geelong refinery in Victoria, fuel terminals and pipelines, and is developing a Geelong Energy Hub and gas terminal project. Its public web presence is a corporate site plus a Salesforce-hosted help centre for its Viva Energy Move service; no public developer API program was found during identity profiling.
image: https://www.vivaenergy.com.au/images/UserUploadedImages/11/viva-logo.svg
layout: provider
modified: '2026-10-22'
name: Viva Energy
nav: Providers
network: true
overview: 'Viva Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Fuel, Oil and Gas, and Refining.


  Viva Energy''s developer surface includes signup flow, documentation, engineering blog, support, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viva-energy/viva-energy-2026-11-03T145910.png
security:
- kind: domain-security
  name: Viva Energy Domain Security
  slug: viva-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viva-energy
tags:
- Company
- Energy
- Fuel
- Oil and Gas
- Refining
- Retail
- Australia
- Aviation
website: https://www.vivaenergy.com.au/
---
