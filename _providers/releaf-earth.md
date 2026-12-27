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
- group: other
  title: ''
  type: Leadership
  url: https://www.wereleaf.earth/team
- group: other
  href: https://artifacts.apis.io/releaf-earth/hosts/releaf-earth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/releaf-earth-hosts.yml
- group: other
  href: https://artifacts.apis.io/releaf-earth/vendors/releaf-earth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/releaf-earth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/releaf-earth/security/releaf-earth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/releaf-earth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wereleaf.earth/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wereleaf.earth/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/releaf-africa
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ReleafAfrica
- group: operate
  title: ''
  type: Contact
  url: https://www.wereleaf.earth/get-in-touch
- group: operate
  title: ''
  type: PressReleases
  url: https://www.wereleaf.earth/press-and-media
coverage:
  checked: '2026-12-23'
  detail: Releaf Earth sells physical biochar and Kraken palm-nut de-shelling machines; its Webflow site (www.wereleaf.earth, redirected from www.releaf.africa) has no developer, docs or API pages in its sitemap, and its SITE geospatial tool is offered only via contact form.
  evidence:
  - status: 200
    url: https://www.wereleaf.earth/
  - status: 200
    url: https://www.wereleaf.earth/sitemap.xml
  - status: 200
    url: https://www.wereleaf.earth/site
  - status: 404
    url: https://www.wereleaf.earth/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Releaf Earth (operated by Releaf MarketPlace Nigeria Limited, formerly Releaf Africa) is a Y Combinator-backed Nigerian company producing industrial biochar for carbon removal. It buys oil palm nuts from smallholder farmers, de-shells them with its patented off-grid Kraken machine, pyrolyzes the resulting palm kernel shells into biochar soil amendment, and uses third-party MRV for carbon removal verification. It also runs SITE, a proprietary geospatial mapping and market-intelligence tool for siting biochar facilities. The company publishes no public API, developer documentation or machine-readable contract.
image: https://cdn.prod.website-files.com/67898505400216f409ef7855/6793b428fca2574daf1f0c2c_Opengraph%20image.png
layout: provider
modified: '2026-12-23'
name: Releaf Earth
nav: Providers
network: true
overview: Releaf Earth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Biochar, Carbon Removal, and Climate.
random_paper: 0
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.5
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Releaf Earth Domain Security
  slug: releaf-earth-domain-security
  summary_line: TLSv1.3 · HSTS
slug: releaf-earth
tags:
- Company
- Agriculture
- Biochar
- Carbon Removal
- Climate
- Nigeria
- Africa
- Sustainability
website: https://www.wereleaf.earth/
---
