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
- description: API documentation is provided on the Technology page of the website. No machine‑readable contract (OpenAPI/GraphQL/etc.) was found.
  name: Portal Instruments API
  slug: portal-instruments-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/portal-instruments/hosts/portal-instruments-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/portal-instruments-hosts.yml
- group: other
  href: https://artifacts.apis.io/portal-instruments/vendors/portal-instruments-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/portal-instruments-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PortalInstruments
- group: auth
  href: https://artifacts.apis.io/portal-instruments/security/portal-instruments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portal-instruments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.portalinstruments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.portalinstruments.com/main
- group: docs
  title: ''
  type: APIReference
  url: https://www.portalinstruments.com/technology
- group: start
  title: ''
  type: GettingStarted
  url: https://www.portalinstruments.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.portalinstruments.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.portalinstruments.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.portalinstruments.com/terms-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/portal-instruments
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/portalcambridge
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.portalinstruments.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Portal Instruments develops the PRIME Nexus™ software-defined drug delivery platform, enabling high‑viscosity biologics to be administered via reusable needle‑free and needle‑based solutions. Based in Cambridge, MA, the company partners with biopharma firms to transform patient self‑injection experiences, offering a platform still in development but supported by extensive clinical collaborations and a growing portfolio of patents and publications.
layout: provider
modified: '2026-12-19'
name: Portal Instruments
nav: Providers
network: true
overview: 'Portal Instruments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Delivery, Healthcare, and Platform.


  Portal Instruments'' developer surface includes documentation, API reference, getting-started guide, engineering blog, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.91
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Portal Instruments Domain Security
  slug: portal-instruments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: portal-instruments
tags:
- Company
- Biotechnology
- Drug Delivery
- Healthcare
- Platform
website: https://www.portalinstruments.com/
---
