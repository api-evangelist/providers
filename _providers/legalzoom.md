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
    agent_skills: verified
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
    mcp_tool_quality: full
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
  score: 18.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/legalzoom/security/legalzoom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/legalzoom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/legalzoom/security/legalzoom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legalzoom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.legalzoom.com
- group: other
  title: ''
  type: BusinessFormation
  url: https://www.legalzoom.com/business
- group: commercial
  title: ''
  type: PersonalLegal
  url: https://www.legalzoom.com/personal
- group: other
  title: ''
  type: AttorneyServices
  url: https://www.legalzoom.com/attorneys
- group: commercial
  title: ''
  type: Pricing
  url: https://www.legalzoom.com/business/business-formation/llc-overview.html
- group: company
  title: ''
  type: About
  url: https://www.legalzoom.com/company/about-us.html
- group: company
  title: ''
  type: Press
  url: https://www.legalzoom.com/press
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.legalzoom.com
- group: other
  title: ''
  type: SECFilings
  url: https://investors.legalzoom.com/financials-and-filings/sec-filings
- group: company
  title: ''
  type: Careers
  url: https://www.legalzoom.com/careers/jobs
- group: company
  title: ''
  type: Partners
  url: https://www.legalzoom.com/business/partners
- group: other
  title: ''
  type: AffiliateProgram
  url: https://www.legalzoom.com/partners/affiliate-program
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.legalzoom.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.legalzoom.com/articles
- group: auth
  title: ''
  type: Security
  url: https://www.legalzoom.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.legalzoom.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.legalzoom.com/legal/terms-of-service
- group: build
  title: ''
  type: GitHub
  url: https://github.com/LegalZoom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/legalzoom-com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/LegalZoom
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/legalzoom
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/legalzoom
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/legalzoom/claude-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/legalzoom/tsindex
created: '2026-05-25'
description: 'LegalZoom.com, Inc. (NASDAQ: LZ) is a Glendale, California online legal technology and services company that helps individuals and small businesses create legal documents and form, run, and grow their businesses without necessarily hiring an attorney. Founded in 1999, LegalZoom offers business formation services (LLC, S-Corp, C-Corp, nonprofit, DBA), registered agent service, EIN/tax ID filing, annual report and compliance filings, business licenses, virtual mail, business banking partnerships, trademark registration, and ongoing bookkeeping and tax services through LZ Books and LZ Tax. On the personal side it provides wills, living trusts, power of attorney, prenuptial agreements, and a partner-driven divorce flow via Divorce.com. Customers access an attorney-network legal advice subscription (LZ Legal Services / business advisory plans) connecting them to independent attorneys for consultations and document review. LegalZoom went public on Nasdaq in 2021 (ticker LZ) and serves
  customers primarily in the United States. The company''s revenue model is transactional document and formation fees plus recurring subscription services (registered agent, compliance, attorney advice, bookkeeping). LegalZoom does not publish a public developer API, OpenAPI specification, SDK, or developer portal; partner integrations (e.g. divorce.com, banking partners, accounting partners) appear to be private commercial arrangements rather than self-service developer APIs. The legalzoom.com web app calls a set of internal hosts under apigw.legalzoom.com (checkout-graphql-public-api, customer, experimentation, revv, attorney-state-service, site-search) but these are first-party and not documented for third-party use.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/legalzoom.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.legalzoom.com over HTTP; 4 tools listed.
  name: LegalZoom MCP Server
  slug: legalzoom
modified: '2026-05-25'
name: LegalZoom
nav: Providers
network: true
overview: 'LegalZoom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, Legal Tech, Business Formation, LLC Formation, and Incorporation.


  LegalZoom''s developer surface includes pricing, engineering blog, GitHub presence, YouTube channel, and 22 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 13.2
      score: 13.1
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 60.0
    operational_transparency: 14.3
  previous_composite: 11.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legalzoom/legalzoom-2026-06-20T184405.png
security:
- kind: domain-security
  name: LegalZoom Domain Security
  slug: legalzoom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LegalZoom Vulnerability Disclosure
  slug: legalzoom-vulnerability-disclosure
  summary_line: no policy recorded
slug: legalzoom
tags:
- Legal
- Legal Tech
- Business Formation
- LLC Formation
- Incorporation
- Registered Agent
- Compliance
- Trademarks
- Legal Documents
- Estate Planning
- Wills
- Living Trusts
- Power of Attorney
- Attorney Network
- Small Business
- Bookkeeping
- Tax Filing
- Public Company
- NASDAQ LZ
website: https://www.legalzoom.com
---
