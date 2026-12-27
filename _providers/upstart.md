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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner-facing reporting API for Upstart's bank and credit-union lending partners. Not publicly documented - its existence and availability are publicly evidenced by the "Reporting API" component on U
  name: Upstart Reporting API
  slug: upstart-reporting-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.upstart.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.upstart.com/news/feed/
- group: company
  title: ''
  type: Website
  url: https://www.upstart.com
- group: company
  title: ''
  type: Blog
  url: https://www.upstart.com/learn/
- group: operate
  title: ''
  type: Support
  url: https://upstarthelp.upstart.com/
- group: start
  title: ''
  type: Login
  url: https://www.upstart.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upstart.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upstart.com/privacy_policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamupstart
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upstart.com
- group: design
  href: https://artifacts.apis.io/upstart/lifecycle/upstart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upstart-lifecycle.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.upstart.com/
- group: auth
  title: ''
  type: Security
  url: https://www.upstart.com/lenders/regulatory-compliance/vulnerability-reporting/
- group: auth
  href: https://artifacts.apis.io/upstart/security/upstart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upstart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upstart/well-known/upstart-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upstart-security.txt
- group: agent
  href: https://artifacts.apis.io/upstart/well-known/upstart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upstart-well-known.yml
- group: auth
  href: https://artifacts.apis.io/upstart/security/upstart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upstart-domain-security.yml
- group: design
  href: https://artifacts.apis.io/upstart/conformance/upstart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upstart-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upstart/llms/upstart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upstart-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teamupstart/mission-control
created: '2026-07-17'
description: 'Upstart is an AI lending marketplace (NASDAQ: UPST) that connects consumers with banks and credit unions, using AI-driven underwriting models to price credit beyond traditional FICO-based scoring. The marketplace offers personal loans, car loan refinancing, debt consolidation, home equity lines of credit, and short-term relief loans - loans are originated by regulated bank and credit-union partners, including lender-branded powered-by-Upstart sites. Upstart''s API surface is partner-facing rather than public: a Reporting API for lending partners is operated at api.upstart.com and publicly tracked on status.upstart.com, but no public developer portal or API documentation is published.'
image: https://d1cy3c0knche0o.cloudfront.net/static/hero_social_thumbnail.jpg
layout: provider
modified: '2026-10-06'
name: Upstart
nav: Providers
network: true
overview: 'Upstart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Credit, and Artificial Intelligence.


  Upstart''s developer surface includes engineering blog, support, and 18 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 20.4
      score: 21.1
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 19.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upstart Domain Security
  slug: upstart-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Upstart Vulnerability Disclosure
  slug: upstart-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Upstart Trust Center
  slug: upstart-trust-center
  summary_line: trust center published
slug: upstart
tags:
- Company
- Fintech
- Lending
- Credit
- Artificial Intelligence
- Personal Loans
- Banking
- Marketplace
website: https://www.upstart.com
---
