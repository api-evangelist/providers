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
  type: BlogRSS
  url: https://www.clerky.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.clerky.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clerky.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.clerky.com/
- group: start
  title: ''
  type: Login
  url: https://app.clerky.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clerky.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clerky.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.clerky.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.clerky.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.clerky.com/
- group: company
  title: ''
  type: About
  url: https://www.clerky.com/about
- group: auth
  href: https://artifacts.apis.io/clerky/security/clerky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clerky-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clerky/terms/clerky-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clerky-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clerky/privacy/clerky-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clerky-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clerky/eligibility/clerky-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clerky-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clerky/ai-preferences/clerky-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clerky-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clerky/data-license/clerky-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clerky-data-license.yml
created: '2026-07-17'
description: Clerky is an online legal service that helps startup founders handle their legal paperwork safely and efficiently. Designed by startup attorneys formerly at a Silicon Valley law firm, Clerky provides software and guided workflows for Delaware incorporation and post-incorporation setup, fundraising (SAFEs, convertible notes, board consents), hiring (offer letters, consulting agreements, equity compensation), commercial documents (NDAs), and ongoing corporate maintenance. Clerky is a Y Combinator portfolio company. It is a legal document assistant rather than a law firm, and does not currently publish a public developer API, developer portal, or programmatic integrations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clerky.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.clerky.com over HTTP.
  name: Clerky MCP Server
  slug: clerky
modified: '2026-10-06'
name: Clerky
nav: Providers
network: true
overview: 'Clerky is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Startups, and Incorporation.


  Clerky''s developer surface includes pricing, signup flow, engineering blog, support, and 13 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clerky/clerky-2026-07-25T205600.png
security:
- kind: domain-security
  name: Clerky Domain Security
  slug: clerky-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clerky
tags:
- Company
- Legal
- Legal Tech
- Startups
- Incorporation
- Fundraising
- Compliance
- Document Automation
- Y Combinator
website: https://www.clerky.com/
---
