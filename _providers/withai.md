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
- group: company
  title: ''
  type: Blog
  url: https://www.multiplier.ai/blog
- group: auth
  href: https://artifacts.apis.io/withai/security/withai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withai-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://withai.co
- group: company
  title: Careers
  type: Careers
  url: https://withai.co/careers
- group: other
  title: Team
  type: Team
  url: https://withai.co/team
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://withai.co/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://withai.co/privacy
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/withai-inc/
- group: company
  title: Twitter
  type: Twitter
  url: https://x.com/withai_inc
- group: other
  title: Y Combinator Profile
  type: YCombinatorProfile
  url: https://www.ycombinator.com/companies/withai
- group: agent
  href: https://artifacts.apis.io/withai/llms/withai-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/withai-llms.txt
- group: other
  href: https://artifacts.apis.io/withai/privacy/withai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/withai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/withai/eligibility/withai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/withai-eligibility.yml
created: '2026-07-17'
description: WithAI is a San Francisco-based Y Combinator (Spring 2026) company building Multiplier, a secure AI platform for institutional investors and independent equity hedge funds. Multiplier unifies structured data, unstructured data, AI agents, human work, and firm knowledge so investment teams can research stocks and manage portfolios more efficiently, with an integration ecosystem spanning Bloomberg, FactSet, Enfusion, Snowflake, and other market data and infrastructure platforms. WithAI does not currently publish a public API, developer portal, or documentation.
image: https://withai.co/icon2.svg
layout: provider
modified: '2026-10-06'
name: WithAI
nav: Providers
network: true
overview: 'WithAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Investment Management, and Hedge Funds.


  WithAI''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/withai/withai-2026-09-02T170838.png
security:
- kind: domain-security
  name: WithAI Domain Security
  slug: withai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: withai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Investment Management
- Hedge Funds
- Financial Services
- Investment Research
website: https://withai.co
---
