---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 1
apis:
- description: Broker and partner API to generate bindable management and professional liability insurance quotes and bind coverage within a partner's own platform with custom branding. Access is granted on applicat
  name: Counterpart Quote & Bind API
  slug: counterpart-quote-bind-api
artifact_total: 3
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://yourcounterpart.com/services/api
- group: operate
  title: ''
  type: Support
  url: https://knowledge.yourcounterpart.com/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.yourcounterpart.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.yourcounterpart.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yourcounterpart.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yourcounterpart.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.yourcounterpart.com
- group: auth
  href: https://artifacts.apis.io/yourcounterpart/security/yourcounterpart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yourcounterpart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yourcounterpart.com
- group: commercial
  href: https://artifacts.apis.io/yourcounterpart/terms/yourcounterpart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yourcounterpart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yourcounterpart/privacy/yourcounterpart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yourcounterpart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yourcounterpart/eligibility/yourcounterpart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yourcounterpart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yourcounterpart/ai-preferences/yourcounterpart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yourcounterpart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yourcounterpart/data-license/yourcounterpart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yourcounterpart-data-license.yml
created: '2026-07-17'
description: Counterpart (yourcounterpart.com) is an insurtech managing general agent offering management and professional liability insurance for small businesses, positioning itself as the first Agentic Insurance system. It underwrites Directors & Officers, Not-For-Profit D&O, Employment Practices, Fiduciary, Commercial Crime, and Miscellaneous Professional Liability coverage, pairing AI-driven underwriting and data infrastructure with 350+ risk-mitigation policy templates and claims management. Counterpart distributes through 2,800+ brokers and exposes a Quote & Bind API partner program that lets brokers and insurtech platforms embed instant bindable quotes and coverage into their own branded workflows.
image: https://images.prismic.io/counterpart-v2-next/aJ95-KTt2nPbaXmO_2400_1260.png?auto=format,compress&w=2400&h=1260
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.yourcounterpart.com over HTTP.
  name: Yourcounterpart MCP Server
  slug: yourcounterpart
modified: '2026-07-21'
name: Yourcounterpart
nav: Providers
network: true
overview: 'Yourcounterpart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Management Liability, Professional Liability, and Underwriting.


  Yourcounterpart''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yourcounterpart/yourcounterpart-2026-09-02T171328.png
security:
- kind: domain-security
  name: Yourcounterpart Domain Security
  slug: yourcounterpart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yourcounterpart
tags:
- Insurance
- Insurtech
- Management Liability
- Professional Liability
- Underwriting
- Quote and Bind
- Small Business
- API Partner
- Brokerage
- Financial Services
website: https://yourcounterpart.com
---
