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
  href: https://artifacts.apis.io/vistagen-therapeutics/hosts/vistagen-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vistagen-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/vistagen-therapeutics/vendors/vistagen-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vistagen-therapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vistagen-therapeutics/security/vistagen-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vistagen-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vistagen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.vistagen.com/about/about-vistagen
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.vistagen.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.vistagen.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.vistagen.com/about/about-vistagen
created: '2026-10-26'
description: VistaGen Therapeutics is a biopharmaceutical company focused on developing innovative treatments for neuropsychiatric disorders using its proprietary nose-to-brain delivery platform. The company’s pipeline includes candidates such as Fasedienol (PH94B) for social anxiety disorder, Itruvone (PH10) for major depressive disorder, and AV-101 for various CNS indications. VistaGen aims to leverage its neurocircuitry expertise to address unmet mental health needs, partnering with academic and industry collaborators to advance clinical programs and expand access to novel therapies.
layout: provider
modified: '2026-10-26'
name: VistaGen Therapeutics
nav: Providers
network: true
overview: 'VistaGen Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Neuroscience, Mental Health, and Drug Development.


  VistaGen Therapeutics'' developer surface includes documentation, API reference, getting-started guide, and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.22
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VistaGen Therapeutics Domain Security
  slug: vistagen-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vistagen-therapeutics
tags:
- Company
- Biopharma
- Neuroscience
- Mental Health
- Drug Development
website: https://www.vistagen.com/
---
