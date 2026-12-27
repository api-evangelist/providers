---
access_model:
  confidence: high
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: No public API · Partner/agent-gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - review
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
- group: auth
  href: https://artifacts.apis.io/brown-brown/security/brown-brown-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brown-brown-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bbrown.com/
- group: company
  title: ''
  type: Website
  url: https://us.bbrown.com/
- group: company
  title: ''
  type: Blog
  url: https://us.bbrown.com/blog/
- group: company
  title: ''
  type: BlogFeeds
  url: https://us.bbrown.com/blog/rss.xml
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.bbrown.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://investor.bbrown.com/rss/news-releases.xml
- group: company
  title: ''
  type: About
  url: https://us.bbrown.com/about/
- group: operate
  title: ''
  type: Support
  url: https://us.bbrown.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://us.bbrown.com/customer-logins
- group: company
  title: ''
  type: Careers
  url: https://us.bbrown.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.bbrown.com/general-terms-of-business
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.bbrown.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/brown-brown/llms/brown-brown-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brown-brown-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brown-brown-insurance
- group: commercial
  href: https://artifacts.apis.io/brown-brown/terms/brown-brown-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brown-brown-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brown-brown/privacy/brown-brown-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brown-brown-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brown-brown/eligibility/brown-brown-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brown-brown-eligibility.yml
created: '2026-07-25'
description: 'Brown & Brown, Inc. (NYSE: BRO) is a Daytona Beach, Florida headquartered insurance brokerage and risk-management intermediary founded in 1939, and one of the largest independent brokers in the United States. Following the 2025 acquisition of Accession Risk Management Group (Risk Strategies and One80 Intermediaries), it reports through two segments: Retail — property and casualty insurance, employee benefits, private client, captive solutions and financial/wealth services — and Specialty Distribution — programs, wholesale brokerage and MGA/binding-authority businesses including Arrowhead. As a distributor rather than a carrier, Brown & Brown places risk with insurers instead of underwriting it, and its US home market has no federal insurance regulator and no open-insurance mandate. Its API posture reflects that honestly: Brown & Brown publishes no public developer portal and no self-serve API. developer.bbrown.com, developers.bbrown.com, docs.bbrown.com and api.bbrown.com do
  not resolve, and every /developers, /api, /partners and /integrations path returns 404. Every discoverable application subdomain is a login wall — agent, client and vendor portals behind Microsoft Entra ID SSO or third-party sign-in. The only real programmatic surface is partner-gated: the Arrowhead Programs "Enterprise API" (EAPI), a quoting integration distributed through comparative raters and aggregators such as CoverHound, Tarmika, Semsee and DAIS, with no public documentation, base URL or specification. No ACORD, AL3, ACORD XML or NGDS reference is published on any Brown & Brown first-party property; carrier data exchange runs, as it does across US retail brokerage, through the agency management system layer — Brown & Brown is a publicly referenced Vertafore AMS360 agency — and IVANS agency download rather than through any API Brown & Brown itself exposes. In July 2026 the company announced an AI-first transformation with Anthropic, McKinsey and Accenture, deploying Claude across
  23,000 teammates and Claude Code across its software engineering organization; that is internal adoption and has so far produced no external API, developer portal or agent-facing surface. The only machine-readable documents Brown & Brown publishes are two RSS feeds — the blog and investor news releases.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Brown & Brown
nav: Providers
network: true
overview: 'Brown & Brown is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United States, Brokerage, Property and Casualty, and Employee Benefits.


  Brown & Brown''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 16.6
      score: 6.3
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 10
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brown-brown/brown-brown-2026-07-25T203954.png
security:
- kind: domain-security
  name: Brown & Brown Domain Security
  slug: brown-brown-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brown-brown
tags:
- Insurance
- United States
- Brokerage
- Property and Casualty
- Employee Benefits
- Wholesale Brokerage
- Managing General Agent
- Risk Management
- Agency Management
website: https://www.bbrown.com/
---
