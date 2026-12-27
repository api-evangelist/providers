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
  href: https://artifacts.apis.io/spareka/hosts/spareka-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spareka-hosts.yml
- group: auth
  href: https://artifacts.apis.io/spareka/security/spareka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spareka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spareka.fr/
- group: company
  title: ''
  type: Blog
  url: https://aide.spareka.fr/
- group: operate
  title: ''
  type: Support
  url: https://www.spareka.fr/contact
- group: operate
  title: ''
  type: Forum
  url: https://forum.spareka.fr/
- group: company
  title: ''
  type: Newsroom
  url: https://www.spareka.fr/espace-presse
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.spareka.fr/fr/prospect
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spareka.fr/cgv-info
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.spareka.fr/informations
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spareka.fr/donnees-personnelles
- group: company
  title: ''
  type: LinkedIn
  url: https://fr.linkedin.com/company/spareka
created: '2026-12-22'
description: Spareka (SASU Spareka, RCS Bobigny 834 272 387, headquartered in Montreuil, France) is a French online retailer of new original and compatible spare parts and accessories for household appliances, pool, garden and gate motorisation equipment. Alongside its e-commerce site it runs free video repair assistance, a repair-help forum (Atelier Spareka), repair guides and a blog, home-repair technician referrals, and a marketplace where third-party sellers can list parts. No public developer API is advertised on its site.
image: https://www.spareka.fr/skin/frontend/sparekav2/default/images/logo/logo-spareka.svg
layout: provider
modified: '2026-12-24'
name: Spareka
nav: Providers
network: true
overview: 'Spareka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Spare Parts, Home Appliances, and Repair.


  Spareka''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.81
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
    discoverability: 50.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spareka Domain Security
  slug: spareka-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spareka
tags:
- Company
- E-Commerce
- Spare Parts
- Home Appliances
- Repair
- Marketplace
- France
website: https://www.spareka.fr/
---
