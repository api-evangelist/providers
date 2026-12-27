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
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sportpoeder-nl/security/sportpoeder-nl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sportpoeder-nl-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sportpoeder-nl/llms/sportpoeder-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sportpoeder-nl-llms.txt
- group: auth
  href: https://artifacts.apis.io/sportpoeder-nl/well-known/sportpoeder-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sportpoeder-nl-security.txt
- group: agent
  href: https://artifacts.apis.io/sportpoeder-nl/well-known/sportpoeder-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sportpoeder-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/sportpoeder-nl/hosts/sportpoeder-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sportpoeder-nl-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sportpoeder.nl/privacybeleid/
- group: company
  title: ''
  type: Blog
  url: https://sportpoeder.nl/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sportpoeder
- group: auth
  href: https://artifacts.apis.io/sportpoeder-nl/security/sportpoeder-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sportpoeder-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sportpoeder-nl/security/sportpoeder-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportpoeder-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sportpoeder.nl/
coverage:
  checked: '2026-11-25'
  detail: The site provides supplement comparison content but offers no public API.
  evidence:
  - status: 404
    url: https://sportpoeder.nl/api
  reason: not-a-software-company
  state: none
created: '2026-11-25'
description: Sportpoeder is a Dutch supplement comparison platform that independently evaluates and ranks sports nutrition products. It offers a SupplementScore, highlights the best deals, provides discount codes, and showcases exclusive promotions. The site aims to help consumers make informed choices about supplements, covering categories such as protein powders, vitamins, minerals, and performance enhancers. By aggregating offers from multiple retailers, Sportpoeder ensures users find the most competitive prices and trustworthy recommendations.
layout: provider
modified: '2026-11-25'
name: Sportpoeder
nav: Providers
network: true
overview: 'Sportpoeder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supplements, Comparison, Dutch, and Health.


  Sportpoeder''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 12.1
      score: 15.5
      weight: 0.15
    base: 10.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 62.5
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sportpoeder Domain Security
  slug: sportpoeder-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sportpoeder Vulnerability Disclosure
  slug: sportpoeder-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sportpoeder-nl
tags:
- Company
- Supplements
- Comparison
- Dutch
- Health
website: https://sportpoeder.nl/
---
