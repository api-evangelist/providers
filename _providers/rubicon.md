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
- group: auth
  href: https://artifacts.apis.io/rubicon/security/rubicon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubicon-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rubicon-global
- group: company
  title: ''
  type: Website
  url: https://www.rubicon.com
- group: company
  title: ''
  type: Blog
  url: https://www.rubicon.com/feed/
created: '2026-07-03'
description: 'Rubicon (formerly NYSE: RBT) is a waste, recycling, and sustainability technology company founded in 2008. It went public in 2022 via a SPAC merger with Founder SPAC at a pro forma valuation of roughly $1.7 billion, branding itself a "digital challenger" to the traditional waste-hauling industry with a marketplace connecting waste generators to independent haulers plus the RUBICONSmartCity fleet-and-routing platform used by more than 70 municipalities. Operating Status: the company subsequently faced severe financial distress - layoffs and debt restructuring in 2023, a June 2024 NYSE delisting, and a May 2024 divestiture of its entire fleet technology and smart-city business unit (RUBICONSmartCity, RUBICONPro, RUBICONPremier) to Rodina Capital for roughly $68 million plus a possible $12 million earnout; those assets were subsequently absorbed by Routeware. In early 2025 Rubicon deregistered its securities and became a privately held company, majority-owned by Jose Miguel Enrich
  through MBI Holdings, and remains the subject of shareholder litigation over the change-of-control terms. The surviving company operates as a smaller enterprise waste brokerage and sustainability-data business built around the RUBICONConnect platform (service, equipment, pickup, and cost visibility for enterprise customers such as Chipotle and FedEx), alongside RUBICONRegWatch compliance tooling, sustainability reporting, technical advisory services, and the Rubicon Now on-demand dumpster-rental service in a handful of cities. rubicon.com publishes no developer portal, no public API reference, and no OpenAPI specification. The only discoverable API artifact tied to the rubicon.com domain is a "Routeware Smartcity Public Api" Swagger UI hosted at a dev subdomain (haulerpublic-api.dev.aws.rubicon.com) - leftover infrastructure from the divested fleet/smart-city business - which returned a 503 Service Unavailable on every check during this review and is not publicly documented or reachable.
  Any hauler or municipal system integration Rubicon references (for example, connecting to city 311 systems) is negotiated per partner and gated behind sales and onboarding rather than exposed through self-serve developer documentation. Pricing across RUBICONConnect and Rubicon''s enterprise services is entirely quote-based and negotiated per contract; no public pricing, tiers, or rate limits are published. This entry is maintained as an honest stub pending any future public API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rubicon.png
layout: provider
modified: '2026-07-03'
name: Rubicon
nav: Providers
network: true
overview: 'Rubicon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Waste Management, Recycling, Sustainability, Circular Economy, and Fleet Management.


  Rubicon''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rubicon/rubicon-2026-09-02T154155.png
security:
- kind: domain-security
  name: Rubicon Domain Security
  slug: rubicon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rubicon
tags:
- Waste Management
- Recycling
- Sustainability
- Circular Economy
- Fleet Management
- Smart City
- Enterprise
- Gated API
website: https://www.rubicon.com
---
