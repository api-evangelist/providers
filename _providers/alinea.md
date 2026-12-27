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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/alinea/llms/alinea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alinea-llms.txt
- group: other
  href: https://artifacts.apis.io/alinea/hosts/alinea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alinea-hosts.yml
- group: build
  href: https://artifacts.apis.io/alinea/integrations/alinea-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alinea-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alinea/vendors/alinea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alinea-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alinea/security/alinea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alinea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alinea-invest.com/
- group: start
  title: ''
  type: SignUp
  url: https://onboarding.alinea-invest.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.alinea-invest.com/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alinea-invest.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alinea-invest.com/legal/alinea-invest-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alinea-invest
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alineainvest/
- group: operate
  title: ''
  type: Support
  url: mailto:support@alinea-invest.com
created: '2026-12-09'
description: Alinea (Alinea Invest, Inc.) is a Y Combinator-backed consumer investing app that matches users to expert-curated model portfolios of ETFs based on their goals, income and time horizon, automates recurring contributions and rebalancing, and offers AI Allie, an AI companion for market news and investing education. Brokerage and custody services are provided by DriveWealth LLC. Alinea does not publish a public developer API or developer documentation.
image: https://cdn.prod.website-files.com/68e6cadc6ecf81b3e5960fb3/69026533ed112a185b3e16d7_opengraph.jpg
layout: provider
modified: '2026-12-09'
name: Alinea
nav: Providers
network: true
overview: 'Alinea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Personal Finance, and Robo-Advisor.


  Alinea''s developer surface includes signup flow, support, and 11 more developer resources.'
plans:
- name: Alinea Plans Pricing
  plan_count: 0
  slug: alinea-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Alinea Rate Limits
  slug: alinea-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 20.6
      score: 13.9
      weight: 0.15
    base: 12.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 4.8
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
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alinea Domain Security
  slug: alinea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alinea
tags:
- Company
- Fintech
- Investing
- Personal Finance
- Robo-Advisor
- ETFs
- Artificial Intelligence
- Consumer
website: https://www.alinea-invest.com/
---
