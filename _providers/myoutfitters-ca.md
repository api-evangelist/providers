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
- description: API reference page discovered but no machine‑readable contract was found
  name: MyOutfitters API
  slug: myoutfitters-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/myoutfitters-ca/llms/myoutfitters-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myoutfitters-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/myoutfitters-ca/well-known/myoutfitters-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myoutfitters-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/myoutfitters-ca/hosts/myoutfitters-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myoutfitters-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/myoutfitters-ca/vendors/myoutfitters-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myoutfitters-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/myoutfitters-ca/security/myoutfitters-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myoutfitters-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myoutfitters.ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://myoutfitters.ca/en/about
- group: docs
  title: ''
  type: Documentation
  url: https://myoutfitters.ca/en
- group: docs
  title: ''
  type: APIReference
  url: https://myoutfitters.ca/en
- group: start
  title: ''
  type: GettingStarted
  url: https://myoutfitters.ca/en
- group: operate
  title: ''
  type: Support
  url: https://myoutfitters.ca/en/contact-us
- group: company
  title: ''
  type: Blog
  url: https://myoutfitters.ca/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myoutfitters.ca/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myoutfitters.ca/en/privacy
coverage:
  checked: '2026-11-18'
  detail: Home page renders a JavaScript shell and no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://myoutfitters.ca/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MyOutfitters.ca operates Canada’s largest directory of outfitters, listing 1,847 businesses that provide hunting, fishing and wilderness lodging experiences. Users can compare territories, cabins, species and per‑person packages across all provinces and book directly with the outfitter, without a middleman.
image: https://lhexheiplbdkbohaxjwl.supabase.co/storage/v1/object/public/outfitter-pictures/site/home/hero/2026-09-14-orignal-automnal-avec-orignal-au-lever-d-1600.webp
layout: provider
modified: '2026-11-18'
name: MyOutfitters.ca
nav: Providers
network: true
overview: 'MyOutfitters.ca is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Outfitting, Hunting, Fishing, Wilderness Lodging, and Travel Booking.


  MyOutfitters.ca''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: MyOutfitters.ca Domain Security
  slug: myoutfitters-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myoutfitters-ca
tags:
- Outfitting
- Hunting
- Fishing
- Wilderness Lodging
- Travel Booking
- Directory
- Canada
website: https://myoutfitters.ca/
---
