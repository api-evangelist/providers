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
  url: https://blog.bibit.id/blog-1?format=rss
- group: auth
  href: https://artifacts.apis.io/bibit/security/bibit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bibit-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bibit.id/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/bibit/security/bibit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bibit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bibit/well-known/bibit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bibit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bibit/well-known/bibit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bibit-security.txt
- group: agent
  href: https://artifacts.apis.io/bibit/llms/bibit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bibit-llms.txt
- group: company
  title: ''
  type: Website
  url: https://bibit.id
- group: company
  title: ''
  type: Blog
  url: https://blog.bibit.id
- group: operate
  title: ''
  type: Support
  url: https://faq.bibit.id/id/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bibit.id/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bibit.id/term
- group: commercial
  href: https://artifacts.apis.io/bibit/terms/bibit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bibit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bibit/privacy/bibit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bibit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bibit/eligibility/bibit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bibit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bibit/data-license/bibit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bibit-data-license.yml
created: '2026-07-17'
description: Bibit is an Indonesian retail investment application that lets everyday users invest in mutual funds (reksa dana), government bonds (SBN/SBR/ORI), fixed-rate bonds, and stocks. Built for beginner investors, it uses robo-advisor technology to recommend diversified portfolios and is licensed by Indonesia's financial regulator OJK. Bibit operates within the Stockbit group and is a portfolio company of Prosus Ventures. As of this profile no public developer API, SDK, or developer portal is published; this repo tracks the company's public surface (security.txt, legal, help, blog) for the API Evangelist network.
image: https://assets.bibit.id/logos/thumbnail-bibit.jpg
layout: provider
modified: '2026-10-06'
name: Bibit
nav: Providers
network: true
overview: 'Bibit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investment, Mutual Funds, and Wealth Management.


  Bibit''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bibit/bibit-2026-10-11T182925.png
security:
- kind: domain-security
  name: Bibit Domain Security
  slug: bibit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bibit Vulnerability Disclosure
  slug: bibit-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bibit
tags:
- Company
- Fintech
- Investment
- Mutual Funds
- Wealth Management
- Indonesia
- Consumer Finance
website: https://bibit.id
---
