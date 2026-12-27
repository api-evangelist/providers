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
    mcp_server: verified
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://shuttlecentral.com
- group: company
  title: ''
  type: Blog
  url: https://shuttlecentral.com/blog
- group: operate
  title: ''
  type: Support
  url: https://shuttlecentral.com/customer-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shuttlecentral.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shuttlecentral.com/aviso-de-privacidad
- group: start
  title: ''
  type: Login
  url: https://ride.shuttlecentral.com/login
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ShuttleCentral
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shuttlecentral/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Shuttle-Central-483437205761142/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/shuttlecentral/
- group: auth
  href: https://artifacts.apis.io/shuttle-central/security/shuttle-central-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shuttle-central-domain-security.yml
created: '2026-07-17'
description: Shuttle Central (shuttlecentral.com) is a ground transportation booking platform for airport and point-to-point shuttle transfers across Mexico, the Caribbean, the United States, and Latin America, covering 100+ destinations including Cancun, Punta Cana, Nassau, Los Cabos, Mexico City, Puerto Vallarta, Montego Bay, and Miami. Travelers book confirmed transfers online with secure payment, instant confirmation, and 24/7 support, and a separate transportation-provider program (shuttlecentralinc.com) lets ground operators sell transfers through the platform. The company is backed by 500 Global.
image: https://shuttlecentral.com/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.shuttlecentral.com over HTTP.
  name: Shuttle Central MCP Server
  slug: shuttle-central
modified: '2026-07-21'
name: Shuttle Central
nav: Providers
network: true
overview: 'Shuttle Central is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Transportation, Ground Transportation, and Airport Shuttle.


  Shuttle Central''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shuttle-central/shuttle-central-2026-09-02T155338.png
security:
- kind: domain-security
  name: Shuttle Central Domain Security
  slug: shuttle-central-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shuttle-central
tags:
- Company
- Travel
- Transportation
- Ground Transportation
- Airport Shuttle
- Booking
- Hospitality
- Mexico
- Caribbean
website: https://shuttlecentral.com
---
