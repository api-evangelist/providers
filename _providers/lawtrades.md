---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.lawtrades.com/
- group: company
  title: ''
  type: Blog
  url: https://www.lawtrades.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.lawtrades.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.lawtrades.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lawtrades.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lawtrades.com/disclaimers-privacy
- group: company
  title: ''
  type: About
  url: https://www.lawtrades.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.lawtrades.com/careers
- group: company
  title: ''
  type: Newsletter
  url: https://www.lawtrades.com/newsletter
- group: other
  title: ''
  type: Podcast
  url: https://podcast.lawtrades.com/
- group: operate
  title: ''
  type: Community
  url: https://www.lawtrades.com/community
- group: other
  title: ''
  type: Events
  url: https://www.lawtrades.com/events
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lawtrades-com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/lawtrades
- group: auth
  href: https://artifacts.apis.io/lawtrades/security/lawtrades-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawtrades-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lawtrades/llms/lawtrades-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lawtrades-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lawtrades/terms/lawtrades-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lawtrades-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lawtrades/privacy/lawtrades-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lawtrades-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lawtrades/eligibility/lawtrades-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lawtrades-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lawtrades/ai-preferences/lawtrades-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lawtrades-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lawtrades/data-license/lawtrades-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lawtrades-data-license.yml
created: '2026-07-17'
description: LawTrades is a legal talent marketplace, founded in 2016, that matches companies with vetted independent attorneys, paralegals, and legal operations professionals on flexible, on-demand terms rather than through traditional law firms or ALSPs. The platform covers eleven practice areas — commercial contracts, corporate law, data privacy and cyber security, intellectual property, labor and employment, legal operations, litigation, M&A, product counsel, real estate, and regulatory compliance — and handles matching, work-log management, invoicing, payments, and real-time spend analytics in-product. A human-in-the-loop AI layer drafts documents and flags risk for lawyer review. LawTrades raised a $6M Series A backed by 500 Global, Draper Associates, Social Capital, and AngelList. As of this enrichment pass the company publishes no public API, developer portal, SDKs, or machine-readable API description.
image: https://cdn.prod.website-files.com/631b8bcafde15c05a06e9106/636c1a2c1b886a4ca4f3f2c6_lawtrades_logo_with_type_black.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lawtrades.com over HTTP.
  name: LawTrades MCP Server
  slug: lawtrades
modified: '2026-07-19'
name: LawTrades
nav: Providers
network: true
overview: 'LawTrades is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Services, Legal Operations, and Marketplace.


  LawTrades'' developer surface includes engineering blog, support, and 19 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 15.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lawtrades/lawtrades-2026-07-25T224647.png
security:
- kind: domain-security
  name: LawTrades Domain Security
  slug: lawtrades-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lawtrades
tags:
- Company
- Legal
- Legal Services
- Legal Operations
- Marketplace
- Talent Marketplace
- Contracts
- Compliance
- Professional Services
- Artificial Intelligence
website: https://www.lawtrades.com/
---
