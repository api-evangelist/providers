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
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/poste-italiane/llms/poste-italiane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poste-italiane-llms.txt
- group: auth
  href: https://artifacts.apis.io/poste-italiane/well-known/poste-italiane-aiutaciamigliorarecfm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/poste-italiane-aiutaciamigliorarecfm-security.txt
- group: agent
  href: https://artifacts.apis.io/poste-italiane/well-known/poste-italiane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poste-italiane-well-known.yml
- group: other
  href: https://artifacts.apis.io/poste-italiane/hosts/poste-italiane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/poste-italiane-hosts.yml
- group: other
  href: https://artifacts.apis.io/poste-italiane/vendors/poste-italiane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/poste-italiane-vendors.yml
- group: auth
  href: https://artifacts.apis.io/poste-italiane/security/poste-italiane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poste-italiane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.poste.it
- group: operate
  title: ''
  type: Support
  url: https://www.poste.it/assistenza
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poste.it/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.mypostedeliverybusiness.it/offertaunica/
- group: other
  href: https://artifacts.apis.io/poste-italiane/privacy/poste-italiane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/poste-italiane-privacy-policy.yml
coverage:
  checked: '2026-10-13'
  detail: The Poste Delivery Business (Delivery Express) parcel API and its credentials are issued only to contracted business customers through the MyPDB portal at mypostedeliverybusiness.it; poste.it publishes an llms.txt but no developer portal, API reference or OpenAPI contract (api.poste.it and developer.poste.it do not resolve).
  evidence:
  - status: 200
    url: https://www.mypostedeliverybusiness.it/offertaunica/
  - status: 200
    url: https://www.poste.it/llms.txt
  - status: 404
    url: https://business.poste.it/business/it/api.html
  reason: customer-only-docs
  state: gated
created: '2026-10-13'
description: Poste Italiane (Gruppo Poste Italiane S.p.A.) is Italy's national postal operator and largest integrated omnichannel services platform, active in logistics, mail and parcels, financial services (BancoPosta), insurance (Poste Vita, Poste Assicura), payments and telecommunications. Its parcel carrier API for Poste Delivery Business (Delivery Express) is available only to contracted business customers via the MyPDB portal; no public developer documentation or machine-readable contract is published. Surfaced via the API Evangelist harvest backlog (market-gap:shipping-logistics).
image: https://www.media.poste.it/f2968aa3-8485-4882-a834-86c8555185ae/lg/webp/conceptbfoto-soggettolg-buonopremium_reveal@2x
layout: provider
modified: '2026-10-13'
name: Poste Italiane
nav: Providers
network: true
overview: 'Poste Italiane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Logistics, Postal Services, and Parcel.


  Poste Italiane''s developer surface includes support and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 13.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/poste-italiane/poste-italiane-2026-11-03T141419.png
security:
- kind: domain-security
  name: Poste Italiane Domain Security
  slug: poste-italiane-domain-security
  summary_line: TLSv1.3 · DMARC
slug: poste-italiane
tags:
- Company
- Shipping
- Logistics
- Postal Services
- Parcel
- Italy
- Financial Services
website: https://www.poste.it
---
