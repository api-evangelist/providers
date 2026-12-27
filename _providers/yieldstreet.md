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
- group: auth
  href: https://artifacts.apis.io/yieldstreet/security/yieldstreet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yieldstreet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.willowwealth.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/yieldstreet_stock/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yieldstreet
- group: company
  title: ''
  type: Blog
  url: https://www.willowwealth.com/blog
- group: auth
  title: ''
  type: Security
  url: https://www.willowwealth.com/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/yieldstreet/well-known/yieldstreet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yieldstreet-security.txt
- group: agent
  href: https://artifacts.apis.io/yieldstreet/well-known/yieldstreet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yieldstreet-well-known.yml
- group: auth
  href: https://artifacts.apis.io/yieldstreet/security/yieldstreet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yieldstreet-vulnerability-disclosure.yml
coverage:
  checked: '2026-08-05'
  detail: Every developer host is NXDOMAIN on both willowwealth.com and the legacy yieldstreet.com (api., developer., docs., dev.), the yieldstreet GitHub org's 14 public repos are internal Scala/Akka and React Native forks with no client library, and no package exists on npm, PyPI or RubyGems - the private-markets platform is sold as an end-user web and mobile product only.
  evidence:
  - status: 0
    url: https://api.willowwealth.com/
  - status: 0
    url: https://developer.willowwealth.com/
  - status: 404
    url: https://www.willowwealth.com/.well-known/api-catalog
  - status: 404
    url: https://www.willowwealth.com/.well-known/agent-card.json
  - status: 404
    url: https://registry.npmjs.org/yieldstreet
  - status: 200
    url: https://api.github.com/orgs/yieldstreet/repos
  - status: 200
    url: https://www.willowwealth.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: Willow Wealth Inc. - formerly Yieldstreet - is a New York City financial technology company that operates an online private-markets investing platform, giving accredited and retail investors access to alternative asset classes including real estate, private credit, private equity, art, legal finance, and third-party evergreen funds from institutional managers. Founded in 2015 by Milind Mehere and Michael Weisz, the platform reports more than 500,000 members and over $6 billion in cumulative investments, and renamed itself Willow Wealth in late 2025. Investors reach it through a web portal and iOS/Android apps; the company publishes no public developer program, API reference, or machine-readable specification.
image: https://www.willowwealth.com/favicon.ico
layout: provider
modified: '2026-08-05'
name: Willow Wealth
nav: Providers
network: true
overview: 'Willow Wealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Alternative Investments, Private Markets, Investing, and Wealth Management.


  Willow Wealth''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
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
    operational_transparency: 14.3
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yieldstreet/yieldstreet-2026-09-02T171255.png
security:
- kind: domain-security
  name: Willow Wealth Domain Security
  slug: yieldstreet-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Willow Wealth Vulnerability Disclosure
  slug: yieldstreet-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: yieldstreet
tags:
- Company
- Alternative Investments
- Private Markets
- Investing
- Wealth Management
- Financial Services
- Fintech
- Real Estate
- Private Credit
website: https://www.willowwealth.com/
---
