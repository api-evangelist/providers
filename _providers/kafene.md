---
access_model:
  confidence: medium
  label: Partner-only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.kafene.com/become-a-kafene-partner
  - https://www.kafene.com/faq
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.kafene.com
- group: company
  title: ''
  type: About
  url: https://www.kafene.com/about-kafene
- group: operate
  title: ''
  type: Support
  url: https://www.kafene.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.kafene.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.kafene.com/newsroom
- group: company
  title: ''
  type: Newsroom
  url: https://www.kafene.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.kafene.com/careers
- group: start
  title: ''
  type: SignUp
  url: https://www.kafene.com/become-a-kafene-partner
- group: start
  title: ''
  type: Login
  url: https://merchant.kafene.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kafene.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kafene.com/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/kafene/llms/kafene-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kafene-llms.txt
- group: auth
  href: https://artifacts.apis.io/kafene/security/kafene-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kafene-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kafene/terms/kafene-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kafene-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kafene/privacy/kafene-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kafene-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kafene/eligibility/kafene-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kafene-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kafene/ai-preferences/kafene-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kafene-ai-preferences.yml
created: '2026-08-01'
description: Kafene is a New York-based point-of-sale financing platform that lets retailers offer transparent lease-to-own (LTO) purchase options to prime and non-prime consumers. Founded in 2019 by Neal Desai and James Schuler, the company underwrites shoppers with an AI-driven risk model that pulls 20,000+ data points to return an approval — up to $5,000 — in seconds, then pays the merchant directly on delivery confirmation while the customer pays weekly or biweekly until ownership. Merchants originate applications from their in-store POS or by sending a text-to-apply link; consumers manage leases and payments in a self-service dashboard. Kafene raised a ~$31M Series B and reaches merchants through financing-waterfall networks such as Versatile Credit and LendPro. As of the 2026-08-01 enrichment probe Kafene publishes no public developer program, no OpenAPI/GraphQL/MCP contract, no SDKs, and no /.well-known discovery surface; its merchant and consumer surfaces are authenticated single-page
  web applications and integration is arranged through Kafene's partner team, not self-serve documentation.
image: https://cdn.prod.website-files.com/66c3383e064576f49e765ed2/6a0d813b7a26a50ddb512855_kafene-logo-horiz-color.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.kafene.com over HTTP.
  name: Kafene MCP Server
  slug: kafene
modified: '2026-08-01'
name: Kafene
nav: Providers
network: true
overview: 'Kafene is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lease-to-Own, and Point-of-Sale.


  Kafene''s developer surface includes support, FAQ, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 15.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kafene/kafene-2026-08-07T171050.png
security:
- kind: domain-security
  name: Kafene Domain Security
  slug: kafene-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kafene
tags:
- Company
- Financial Services
- Fintech
- Lease-to-Own
- Point-of-Sale
- Consumer Finance
- Retail
- Underwriting
- Payments
website: https://www.kafene.com
---
