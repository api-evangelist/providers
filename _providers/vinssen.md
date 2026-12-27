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
  href: https://artifacts.apis.io/vinssen/security/vinssen-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vinssen-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/vinssen/hosts/vinssen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vinssen-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vinssen.com/theme/responsive_vinssen/terms.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vinssen.com/theme/responsive_vinssen/privacy.php
- group: auth
  href: https://artifacts.apis.io/vinssen/security/vinssen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vinssen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vinssen/security/vinssen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinssen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vinssen.com/
- group: operate
  title: ''
  type: Support
  url: https://www.vinssen.com/contact/write
- group: company
  title: ''
  type: Blog
  url: https://www.vinssen.com/news
created: '2026-12-24'
description: VINSSEN (빈센) is a South Korean clean-energy company that develops hydrogen fuel cell and immersion-cooled lithium-ion battery systems for marine propulsion and onshore power. Its solutions include battery electric propulsion, PEM fuel cell propulsion, hybrid fuel cell/battery propulsion and containerized standalone zero-carbon power generation, alongside battery packs and fuel cell power modules. No public developer API, documentation or developer portal was found on its website.
image: https://www.vinssen.com/theme/responsive_vinssen/include/img/og_logo.png
layout: provider
modified: '2026-12-24'
name: VINSSEN
nav: Providers
network: true
overview: 'VINSSEN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hydrogen Fuel Cells, Batteries, Marine Propulsion, and Clean Energy.


  VINSSEN''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.2
      score: 17.5
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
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
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VINSSEN Domain Security
  slug: vinssen-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: VINSSEN Vulnerability Disclosure
  slug: vinssen-vulnerability-disclosure
  summary_line: no policy recorded
slug: vinssen
tags:
- Company
- Hydrogen Fuel Cells
- Batteries
- Marine Propulsion
- Clean Energy
- Electric Vessels
- South Korea
website: https://www.vinssen.com/
---
