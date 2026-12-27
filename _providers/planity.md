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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API referenced in support documentation
  name: Planity API
  slug: planity-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/planity/llms/planity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planity-llms.txt
- group: agent
  href: https://artifacts.apis.io/planity/well-known/planity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planity-well-known.yml
- group: other
  href: https://artifacts.apis.io/planity/hosts/planity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/planity-hosts.yml
- group: other
  href: https://artifacts.apis.io/planity/vendors/planity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/planity-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planity.com/cgu
- group: operate
  title: ''
  type: Support
  url: https://support.planity.com/hc/fr
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planity.com/politique-de-confidentialite
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/planity
- group: auth
  href: https://artifacts.apis.io/planity/security/planity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.planity.com/
coverage:
  checked: '2026-12-19'
  detail: Support site provides documentation but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 0
    url: https://api.planity.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Planity is a French beauty services platform that connects consumers with over 50,000 professional hairdressers, barbers, nail technicians and wellness specialists across France. The website allows users to browse, book and pay for appointments online, offering features such as gift cards, loyalty programs, and real‑time availability. Professionals use the platform to manage their schedules, attract new clients, and grow their business. Planity’s digital marketplace aims to simplify the beauty and wellness booking experience for both customers and service providers.
image: https://mms.cdn.global.prodsharedsvc.planityapp.com/planity/image/upload/portail/illustrations/HOMEPAGE/MAIN_2023/Thumbnail2-FR.jpg
layout: provider
modified: '2026-12-19'
name: Planity
nav: Providers
network: true
overview: 'Planity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Beauty, Booking, Marketplace, France, and Services.


  Planity''s developer surface includes support and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Planity Domain Security
  slug: planity-domain-security
  summary_line: TLSv1.3 · DMARC
slug: planity
tags:
- Beauty
- Booking
- Marketplace
- France
- Services
website: https://www.planity.com/
---
