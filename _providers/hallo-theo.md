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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.hallotheo.de/en/home-en/
- group: company
  title: ''
  type: Blog
  url: https://hallotheo.de/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hallotheo.de/en/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://hallotheo.de/en/imprint
- group: operate
  title: ''
  type: Support
  url: https://hallotheo.de/en/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/theohausverwaltung
- group: auth
  href: https://artifacts.apis.io/hallo-theo/security/hallo-theo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hallo-theo-domain-security.yml
- group: other
  href: https://artifacts.apis.io/hallo-theo/privacy/hallo-theo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hallo-theo-privacy-policy.yml
created: '2026-07-17'
description: Hallo theo (rebranding to "Theo") is a German residential property management company (Hausverwaltung) that manages homeowners' associations (WEG/HOA), rental apartment buildings, and commercial properties across Germany. With 150+ experts and local teams in Berlin, Frankfurt am Main, Munich, Stuttgart, and Wildeshausen, the company manages over 20,000 units and is Section 26a HOA-certified, combining on-the-ground regional teams with central specialists in law, technology, and finance. Backed by Insight Partners, it offers HOA management, property management, commercial property management, succession, and sale-and-stay-on services to co-owners and building owners. This is a services company with a marketing/lead website (built on Framer + HubSpot); it publishes no public developer API, SDK, documentation, or developer portal.
image: https://framerusercontent.com/assets/0L9tNjtweG0L7WRHr8UuBJJDnc.png
layout: provider
modified: '2026-07-19'
name: hallo theo
nav: Providers
network: true
overview: 'hallo theo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Management, Real Estate, PropTech, and HOA Management.


  hallo theo''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hallo-theo/hallo-theo-2026-07-25T220542.png
security:
- kind: domain-security
  name: hallo theo Domain Security
  slug: hallo-theo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hallo-theo
tags:
- Company
- Property Management
- Real Estate
- PropTech
- HOA Management
- Germany
- Facilities Management
website: https://www.hallotheo.de/en/home-en/
---
