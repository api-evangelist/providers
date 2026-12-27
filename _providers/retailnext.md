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
- group: company
  title: ''
  type: BlogRSS
  url: https://retailnext.net/resources/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/retailnext/security/retailnext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retailnext-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://retailnext.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://retailnext.net/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://retailnext.net/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://retailnext.net/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://retailnext.net/about/support
- group: company
  title: ''
  type: Blog
  url: https://retailnext.net/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/retailnext
- group: auth
  href: https://artifacts.apis.io/retailnext/well-known/retailnext-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/retailnext-security.txt
- group: agent
  href: https://artifacts.apis.io/retailnext/well-known/retailnext-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/retailnext-well-known.yml
- group: auth
  href: https://artifacts.apis.io/retailnext/security/retailnext-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/retailnext-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://retailnext.net/security-report
- group: commercial
  href: https://artifacts.apis.io/retailnext/terms/retailnext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/retailnext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/retailnext/privacy/retailnext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/retailnext-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/retailnext/eligibility/retailnext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/retailnext-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/retailnext/data-license/retailnext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/retailnext-data-license.yml
created: '2026-07-17'
description: RetailNext is an AI-powered in-store retail analytics platform that helps physical retailers understand shopper behavior and optimize store operations. Its product suite spans traffic analytics (real-time foot-traffic counting and benchmarking across locations), shopper journey and zone insights (which layouts convert and where shoppers are lost), asset protection and loss prevention that combines video intelligence with shopper analytics, and Pulse AI, a conversational layer for answering retail questions in plain language. The platform is used by 600+ retailers across 100+ countries, including brands such as Macy's, Sephora, and Calvin Klein. RetailNext is a Battery Ventures portfolio company. It maintains a public GitHub organization of open-source infrastructure tooling and publishes a responsible-disclosure security program, but does not currently expose a publicly documented developer API or portal.
image: https://retailnext.net/hubfs/RetailNext_Logo.png
layout: provider
modified: '2026-10-06'
name: RetailNext
nav: Providers
network: true
overview: 'RetailNext is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Retail Analytics, In-Store Analytics, and Shopper Analytics.


  RetailNext''s developer surface includes pricing, support, engineering blog, and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.24
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/retailnext/retailnext-2026-09-02T153624.png
security:
- kind: domain-security
  name: RetailNext Domain Security
  slug: retailnext-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RetailNext Vulnerability Disclosure
  slug: retailnext-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: retailnext
tags:
- Company
- Retail
- Retail Analytics
- In-Store Analytics
- Shopper Analytics
- Foot Traffic
- Loss Prevention
- Computer Vision
- Physical Retail
website: https://retailnext.net/
---
