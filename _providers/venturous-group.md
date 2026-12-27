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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/venturous-group/hosts/venturous-group-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/venturous-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/venturous-group/vendors/venturous-group-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/venturous-group-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.venturousgroup.com/newsletters/register-now-to-join-2000-others-one-week-left-till-smart-citytech-week-starting-next-monday/
- group: auth
  href: https://artifacts.apis.io/venturous-group/security/venturous-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venturous-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.venturousgroup.com/
- group: company
  title: ''
  type: About
  url: https://www.venturousgroup.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.venturousgroup.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://www.venturousgroup.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.venturousgroup.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/venturous-group
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Venturous_Group
coverage:
  checked: '2026-12-24'
  detail: Venturous Group's site (www.venturousgroup.com) is a Citytech investor/business-builder marketing site whose homepage and 25KB sitemap contain no developer, API, OpenAPI, GraphQL or webhook references, and contract discovery on www. and api.venturousgroup.com found no spec.
  evidence:
  - status: 200
    url: https://www.venturousgroup.com/
  - status: 200
    url: https://www.venturousgroup.com/sitemap.xml
  - status: 404
    url: https://www.venturousgroup.com/wp-json/
  - status: 404
    url: https://github.com/venturous-group
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Venturous Group (Venturous Group Limited, "The Citytech Group") is a Citytech business builder and investor that creates, builds and invests in technology companies, starting from China, to make cities smarter, more liveable, sustainable and productive. Its focus sectors are Smart Buildings, Smart Energy and Smart Computing, and it co-creates through partnerships and joint ventures, co-develops businesses with partners, and invests in private companies with portfolio examples including Neuron Digital Group, Anjie, SwanLink and iSoftStone Group. It was surfaced via the API Evangelist harvest backlog from a secondary-market listing; no public API or developer portal is published on its site.
image: https://ik.imagekit.io/webxngcnz/venturous-web/images/venturous-favicon_HMisRZOT1.png
layout: provider
modified: '2026-12-24'
name: Venturous Group
nav: Providers
network: true
overview: 'Venturous Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Citytech, Smart Cities, Smart Buildings, and Smart Energy.


  Venturous Group''s developer surface includes signup flow, engineering blog, support, and 8 more developer resources.'
plans:
- name: Venturous Group Plans Pricing
  plan_count: 0
  slug: venturous-group-plans-pricing
random_paper: 21
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Venturous Group Domain Security
  slug: venturous-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: venturous-group
tags:
- Company
- Citytech
- Smart Cities
- Smart Buildings
- Smart Energy
- Smart Computing
- Venture Capital
- China
website: https://www.venturousgroup.com/
---
