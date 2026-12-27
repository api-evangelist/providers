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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/millicom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/millicom/hosts/millicom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/millicom-hosts.yml
- group: other
  href: https://artifacts.apis.io/millicom/vendors/millicom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/millicom-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Millicom
- group: auth
  href: https://artifacts.apis.io/millicom/security/millicom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/millicom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.millicom.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.millicom.com/developer-portal
- group: docs
  title: ''
  type: Documentation
  url: https://www.millicom.com/our-company
- group: docs
  title: ''
  type: APIReference
  url: https://www.millicom.com/our-company/brands
- group: start
  title: ''
  type: GettingStarted
  url: https://www.millicom.com/what-we-do/consumer
- group: operate
  title: ''
  type: Support
  url: https://www.millicom.com/contact-info
- group: company
  title: ''
  type: Blog
  url: https://www.millicom.com/media-center/blogs
- group: company
  title: ''
  type: Investors
  url: https://www.millicom.com/investors
- group: other
  title: ''
  type: MediaCenter
  url: https://www.millicom.com/media-center
- group: company
  title: ''
  type: Careers
  url: https://www.millicom.com/our-company/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.millicom.com/privacy-statements
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.millicom.com/terms-of-use
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.millicom.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Millicom is a leading telecommunications and digital services provider operating across Latin America and the Caribbean. It offers mobile, broadband, and pay‑TV services under the Tigo brand, serving millions of customers with innovative connectivity solutions and digital lifestyle offerings. The company focuses on expanding digital inclusion, delivering high‑quality network experiences, and driving growth through strategic investments and partnerships.
layout: provider
modified: '2026-11-30'
name: Millicom
nav: Providers
network: true
overview: 'Millicom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Mobile, Digital, Latin America, and Services.


  Millicom''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 20.4
      score: 6.0
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Millicom Domain Security
  slug: millicom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: millicom
tags:
- Telecommunications
- Mobile
- Digital
- Latin America
- Services
website: https://www.millicom.com/
---
