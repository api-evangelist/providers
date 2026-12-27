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
  href: https://artifacts.apis.io/westfund/well-known/westfund-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/westfund-well-known.yml
- group: other
  href: https://artifacts.apis.io/westfund/hosts/westfund-hosts.yml
  title: ''
  type: Hosts
  url: hosts/westfund-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.westfund.com.au/terms-conditions/
- group: start
  title: ''
  type: SignUp
  url: https://www.westfund.com.au/corporate-pages/register-your-interest/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westfund.com.au/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.westfund.com.au/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.westfund.com.au/blog/
- group: auth
  href: https://artifacts.apis.io/westfund/security/westfund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westfund-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.westfund.com.au
coverage:
  checked: '2026-11-28'
  detail: Westfund Health Insurance provides only member portal access and no public developer API.
  evidence:
  - status: 200
    url: https://www.westfund.com.au
  reason: tenant-only
  state: none
created: '2026-11-28'
description: Westfund Health Insurance is an Australian not‑for‑profit health insurer offering a range of private health cover options, including hospital, extras, ambulance and overseas visitor health. It provides members with access to a network of health services, digital health tools, and community programs. The organisation emphasizes affordability, transparency and community wellbeing, operating under the Westfund Limited brand and serving individuals, families and seniors across Australia.
image: https://www.westfund.com.au/media/ojkfluta/westfund_healthinsurance_logo_orange.png
layout: provider
modified: '2026-11-28'
name: Westfund Health Insurance
nav: Providers
network: true
overview: 'Westfund Health Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Insurance, Not-for-profit, Australia, and Healthcare.


  Westfund Health Insurance''s developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Westfund Health Insurance Domain Security
  slug: westfund-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: westfund
tags:
- Health
- Insurance
- Not-for-profit
- Australia
- Healthcare
website: https://www.westfund.com.au
---
