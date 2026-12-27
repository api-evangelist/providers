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
- group: agent
  href: https://artifacts.apis.io/malaysian-communications-and-multimedia-commission-mcmc/llms/malaysian-communications-and-multimedia-commission-mcmc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/malaysian-communications-and-multimedia-commission-mcmc-llms.txt
- group: other
  href: https://artifacts.apis.io/malaysian-communications-and-multimedia-commission-mcmc/hosts/malaysian-communications-and-multimedia-commission-mcmc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/malaysian-communications-and-multimedia-commission-mcmc-hosts.yml
- group: other
  href: https://artifacts.apis.io/malaysian-communications-and-multimedia-commission-mcmc/vendors/malaysian-communications-and-multimedia-commission-mcmc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/malaysian-communications-and-multimedia-commission-mcmc-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.mcmc.gov.my/Media/Photo-Gallery
- group: auth
  href: https://artifacts.apis.io/malaysian-communications-and-multimedia-commission-mcmc/security/malaysian-communications-and-multimedia-commission-mcmc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malaysian-communications-and-multimedia-commission-mcmc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mcmc.gov.my/en/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mcmc.gov.my/Privacy-Policy
- group: start
  title: ''
  type: SignUp
  url: https://www.mcmc.gov.my/legal/registers
- group: other
  href: https://artifacts.apis.io/malaysian-communications-and-multimedia-commission-mcmc/privacy/malaysian-communications-and-multimedia-commission-mcmc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/malaysian-communications-and-multimedia-commission-mcmc-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: The MCMC website provides no developer program or public API documentation.
  evidence:
  - status: 200
    url: https://www.mcmc.gov.my/en/home
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: The Malaysian Communications and Multimedia Commission (MCMC) is the regulatory authority overseeing communications, multimedia, and broadcasting services in Malaysia. It administers licensing, spectrum allocation, consumer protection, and promotes digital transformation across the nation, providing public resources, reports, and guidance for industry stakeholders.
image: https://www.mcmc.gov.my/skmmgovmy/media/Assets/meta-og-image.jpg
layout: provider
modified: '2026-10-26'
name: Malaysian Communications and Multimedia Commission (MCMC)
nav: Providers
network: true
overview: 'Malaysian Communications and Multimedia Commission (MCMC) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Telecommunications, Regulations, and Malaysia.


  Malaysian Communications and Multimedia Commission (MCMC)''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 20.4
      score: 6.0
      weight: 0.15
    base: 10.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/malaysian-communications-and-multimedia-commission-mcmc/malaysian-communications-and-multimedia-commission-mcmc-2026-11-03T135316.png
security:
- kind: domain-security
  name: Malaysian Communications and Multimedia Commission (MCMC) Domain Security
  slug: malaysian-communications-and-multimedia-commission-mcmc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: malaysian-communications-and-multimedia-commission-mcmc
tags:
- Company
- Government
- Telecommunications
- Regulations
- Malaysia
website: https://www.mcmc.gov.my/en/home
---
