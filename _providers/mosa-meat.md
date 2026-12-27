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
  href: https://artifacts.apis.io/mosa-meat/security/mosa-meat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosa-meat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mosameat.com/
- group: company
  title: ''
  type: Blog
  url: https://mosameat.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://mosameat.com/blog?format=rss
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mosameat.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://mosameat.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://mosameat.com/faq
- group: company
  title: ''
  type: Careers
  url: https://mosameat.com/careers
- group: company
  title: ''
  type: PressKit
  url: https://mosameat.com/press-kit
- group: other
  href: https://artifacts.apis.io/mosa-meat/privacy/mosa-meat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mosa-meat-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Mosa Meat is a cultivated-beef manufacturer whose entire web presence is a 101-page Squarespace marketing site (blog, careers, FAQ, press kit, investor page) with no developer section, no api/developer/docs subdomain resolving in DNS, and no GitHub organization under any spelling of the name.
  evidence:
  - status: 404
    url: https://mosameat.com/openapi.json
  - status: 404
    url: https://mosameat.com/.well-known/agent-card.json
  - status: 404
    url: https://mosameat.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/mosameat
  - status: 200
    url: https://mosameat.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Mosa Meat is a European food technology company headquartered in Maastricht, the Netherlands, founded in 2016 as a spin-off of Maastricht University by Mark Post and Peter Verstrate. The company develops cultivated (cell-cultured) beef using cellular agriculture: a small cell sample taken from a cow is nurtured through natural processes into muscle and fat tissue, which the company states can yield up to 80,000 burgers from a single sample. Mosa Meat produced the world''s first cultured beef hamburger in 2013 and now operates the Mosa C.A.M.P.U.S. (Center for Advanced Meat Production, Upscaling, and Sustainability) in Maastricht, reported as the largest cultivated meat campus in the world. It is a B Corp certified organization pursuing regulatory approval and market entry for cultivated beef burgers. Mosa Meat is a laboratory and food production business; it publishes no developer program, public API, or machine-readable API contract.'
image: http://static1.squarespace.com/static/5f58b0094108a94a07e7dbd2/t/650d53aebdd64a47a823c81c/1695372211924/LinkedIn+Banner+2023.png?format=1500w
layout: provider
modified: '2026-08-26'
name: Mosa Meat
nav: Providers
network: true
overview: 'Mosa Meat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Technology, Cultivated Meat, Cellular Agriculture, and Biotechnology.


  Mosa Meat''s developer surface includes engineering blog, FAQ, and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.63
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mosa-meat/mosa-meat-2026-09-02T150637.png
security:
- kind: domain-security
  name: Mosa Meat Domain Security
  slug: mosa-meat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mosa-meat
tags:
- Company
- Food Technology
- Cultivated Meat
- Cellular Agriculture
- Biotechnology
- Agriculture
- Sustainability
- Netherlands
website: https://mosameat.com/
---
