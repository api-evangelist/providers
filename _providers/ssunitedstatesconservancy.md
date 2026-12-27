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
  href: https://artifacts.apis.io/ssunitedstatesconservancy/hosts/ssunitedstatesconservancy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ssunitedstatesconservancy-hosts.yml
- group: other
  href: https://artifacts.apis.io/ssunitedstatesconservancy/vendors/ssunitedstatesconservancy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ssunitedstatesconservancy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ssunitedstatesconservancy/security/ssunitedstatesconservancy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ssunitedstatesconservancy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ssusc.org/
- group: company
  title: ''
  type: About
  url: https://www.ssusc.org/about
- group: operate
  title: ''
  type: Contact
  url: https://www.ssusc.org/contact
- group: company
  title: ''
  type: Newsroom
  url: https://www.ssusc.org/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ssusc.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ssusc.org/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/ssusc/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/videossusc
coverage:
  checked: '2026-12-24'
  detail: www.ssusc.org is a Squarespace nonprofit site (exhibitions, store, donations) whose pages and sitemap link no developer docs, API reference or portal, and OpenAPI/GraphQL/AsyncAPI/MCP probes on ssusc.org, www.ssusc.org and api.ssusc.org found no contract.
  evidence:
  - status: 200
    url: https://www.ssusc.org/
  - status: 200
    url: https://www.ssusc.org/about
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: The SS United States Conservancy is an independent nonprofit organization, incorporated in Washington, DC in 2009, that leads the global effort to celebrate and commemorate the SS United States, "America's Flagship" ocean liner, and to ensure its legacy educates and inspires future generations. It grew out of the SS United States Preservation Society (founded 1992), purchased the ship in 2011, and today runs digital exhibitions, documentary and oral history programs, a future museum project, an online store and donor and membership programs. Its website is a Squarespace site; it publishes no public developer API.
image: https://static1.squarespace.com/static/5df6b4db88a9697f28878602/t/5df6b56103e32e5334a958e8/1576449378140/ssusc_twitter_icon.png?format=1500w
layout: provider
modified: '2026-12-24'
name: SS United States Conservancy
nav: Providers
network: true
overview: 'SS United States Conservancy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Historic Preservation, Maritime History, and Museums.


  SS United States Conservancy''s developer surface includes YouTube channel and 10 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SS United States Conservancy Domain Security
  slug: ssunitedstatesconservancy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ssunitedstatesconservancy
tags:
- Company
- Non-Profit
- Historic Preservation
- Maritime History
- Museums
- Cultural Heritage
website: https://www.ssusc.org/
---
