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
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/the-business-of-fashion/security/the-business-of-fashion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-business-of-fashion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.businessoffashion.com
- group: company
  title: ''
  type: Blog
  url: https://www.businessoffashion.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.businessoffashion.com/subscriptions/packages/
- group: start
  title: ''
  type: SignUp
  url: https://www.businessoffashion.com/subscriptions/packages/
- group: operate
  title: ''
  type: Support
  url: https://www.businessoffashion.com/subscriptions/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.businessoffashion.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.businessoffashion.com/privacy-policy/05-02-2025_BoF_Privacy_Policy.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/business-of-fashion
- group: commercial
  href: https://artifacts.apis.io/the-business-of-fashion/terms/the-business-of-fashion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-business-of-fashion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-business-of-fashion/privacy/the-business-of-fashion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-business-of-fashion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-business-of-fashion/eligibility/the-business-of-fashion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-business-of-fashion-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/the-business-of-fashion/data-license/the-business-of-fashion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-business-of-fashion-data-license.yml
created: '2026-07-17'
description: The Business of Fashion (BoF) is an authoritative digital media and intelligence company founded by Imran Amed in 2007, serving the global fashion and luxury industry. It publishes news, analysis, case studies and industry data, and operates subscription products including BoF Professional membership, BoF Insights research reports, events and online courses. Backed by Index Ventures. BoF publishes no public developer API; this profile captures the company's public web, subscription and legal surface plus a domain-security probe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-business-of-fashion.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.businessoffashion.com over HTTP; 2 tools listed.
  name: The Business of Fashion MCP Server
  slug: the-business-of-fashion
modified: '2026-07-21'
name: The Business of Fashion
nav: Providers
network: true
overview: 'The Business of Fashion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Fashion, Publishing, and News.


  The Business of Fashion''s developer surface includes engineering blog, pricing, signup flow, support, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 4.8
  previous_composite: 16.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-business-of-fashion/the-business-of-fashion-2026-10-11T193248.png
security:
- kind: domain-security
  name: The Business of Fashion Domain Security
  slug: the-business-of-fashion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-business-of-fashion
tags:
- Company
- Media
- Fashion
- Publishing
- News
- Luxury
- Market Intelligence
website: https://www.businessoffashion.com
---
