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
  href: https://artifacts.apis.io/defence-science-technology-laboratories-dstl/hosts/defence-science-technology-laboratories-dstl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/defence-science-technology-laboratories-dstl-hosts.yml
- group: other
  href: https://artifacts.apis.io/defence-science-technology-laboratories-dstl/vendors/defence-science-technology-laboratories-dstl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/defence-science-technology-laboratories-dstl-vendors.yml
- group: build
  href: https://artifacts.apis.io/defence-science-technology-laboratories-dstl/packages/defence-science-technology-laboratories-dstl-packages.yml
  title: ''
  type: SDKs
  url: packages/defence-science-technology-laboratories-dstl-packages.yml
- group: build
  href: https://artifacts.apis.io/defence-science-technology-laboratories-dstl/packages/defence-science-technology-laboratories-dstl-packages.yml
  title: ''
  type: Packages
  url: packages/defence-science-technology-laboratories-dstl-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gov.uk/help/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.gov.uk/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gov.uk/help/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: http://www.dstl.gov.uk/news
- group: docs
  title: ''
  type: Documentation
  url: http://www.dstl.gov.uk/athena/docs/mod%20athena%20leaflet.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dstl
- group: auth
  href: https://artifacts.apis.io/defence-science-technology-laboratories-dstl/security/defence-science-technology-laboratories-dstl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defence-science-technology-laboratories-dstl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.dstl.gov.uk
coverage:
  checked: '2026-10-23'
  detail: The provider's website does not publish any machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.gov.uk/government/organisations/defence-science-and-technology-laboratory
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: Defence Science & Technology Laboratories (Dstl) is the UK government’s dedicated research and development organisation for defence and security. It delivers scientific and technological innovation to support national security, works with industry and academia, and publishes research, data and APIs across a range of domains including cyber, AI, and advanced materials.
image: https://assets.publishing.service.gov.uk/media/6791021120bce57216a2f17a/Dstl_delivering_mission_success_960x640.png
layout: provider
modified: '2026-10-23'
name: Defence Science & Technology Laboratories (Dstl)
nav: Providers
network: true
overview: 'Defence Science & Technology Laboratories (Dstl) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Defence, Research, Technology, Government, and United Kingdom.


  Defence Science & Technology Laboratories (Dstl)''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 13.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defence-science-technology-laboratories-dstl/defence-science-technology-laboratories-dstl-2026-11-03T130444.png
security:
- kind: domain-security
  name: Defence Science & Technology Laboratories (Dstl) Domain Security
  slug: defence-science-technology-laboratories-dstl-domain-security
  summary_line: DMARC
slug: defence-science-technology-laboratories-dstl
tags:
- Defence
- Research
- Technology
- Government
- United Kingdom
website: http://www.dstl.gov.uk
---
