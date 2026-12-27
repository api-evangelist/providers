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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/vennre/security/vennre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vennre-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vennre.com
- group: company
  title: ''
  type: About
  url: https://vennre.com/about
- group: start
  title: ''
  type: SignUp
  url: https://vennre.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://vennre.com/faq
- group: company
  title: ''
  type: Blog
  url: https://vennre.com/insightsmedia
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vennre.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vennre.com/privacypolicy
- group: auth
  title: ''
  type: Compliance
  url: https://vennre.com/regulation-compliance
- group: commercial
  href: https://artifacts.apis.io/vennre/terms/vennre-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vennre-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vennre/privacy/vennre-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vennre-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vennre/eligibility/vennre-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vennre-eligibility.yml
created: '2026-07-17'
description: Vennre is a Sharia-compliant private-market investing platform built for HENRYs (High Earners, Not Rich Yet). It curates and vets institutional-grade opportunities across real estate, private equity, venture capital and private credit from leading global managers, lowering entry thresholds so members can start building wealth from as little as $5,000. Delivered through a mobile app and web experience with a smart wallet, portfolio tracking and personalized wealth coaching, the platform is regulated in the UK as an appointed representative of Talbot Capital Ltd (FCA FRN 489839) and operates in Saudi Arabia under the Capital Market Authority (CMA License 19206-20). Vennre is a consumer wealthtech product; no public developer API or developer platform is published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vennre.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vennre.com over HTTP.
  name: Vennre MCP Server
  slug: vennre
modified: '2026-07-21'
name: Vennre
nav: Providers
network: true
overview: 'Vennre is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, WealthTech, Wealth Management, and Private Markets.


  Vennre''s developer surface includes signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 15.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vennre/vennre-2026-09-02T165639.png
security:
- kind: domain-security
  name: Vennre Domain Security
  slug: vennre-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vennre
tags:
- Company
- Fintech
- WealthTech
- Wealth Management
- Private Markets
- Investing
- Sharia-Compliant
- Real Estate
- Private Equity
- Venture Capital
website: https://vennre.com
---
