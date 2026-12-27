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
- group: auth
  title: ''
  type: Security
  url: https://volaren.com/terms
- group: auth
  href: https://artifacts.apis.io/volaren/security/volaren-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/volaren-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/volaren/hosts/volaren-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/volaren-hosts.yml
- group: build
  href: https://artifacts.apis.io/volaren/integrations/volaren-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/volaren-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/volaren/vendors/volaren-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/volaren-vendors.yml
- group: auth
  href: https://artifacts.apis.io/volaren/security/volaren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volaren-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.volaren.com
- group: start
  title: ''
  type: Login
  url: https://app.volaren.com/#/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.volaren.com/#/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://volaren.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://volaren.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/volaren-inc
- group: company
  title: ''
  type: Twitter
  url: https://x.com/volarenhq
- group: other
  title: ''
  type: Subprocessors
  url: https://volaren.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://volaren.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://volaren.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://volaren.com/terms
coverage:
  checked: '2026-12-24'
  detail: Volaren is a consumer AI investment-advice app (web at app.volaren.com, mobile, SMS); its site links only sign-in/sign-up, privacy, terms and SEC filings, with no docs, API reference, llms.txt or developer page, and no OpenAPI/GraphQL/MCP was found on volaren.com, www.volaren.com, app.volaren.com or api.volaren.com.
  evidence:
  - status: 200
    url: https://volaren.com/
  - status: 404
    url: https://volaren.com/llms.txt
  - status: 404
    url: https://volaren.com/sitemap.xml
  - status: 200
    url: https://app.volaren.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Volaren Inc. is a Y Combinator-backed, SEC-registered investment adviser (CRD 344957) offering an always-on AI financial advisor. Clients talk to it by text message, in a mobile app and on desktop for planning, retirement goals, tax questions and market analysis, and it can invest for them in US stocks and ETFs inside limits they set. Client money stays in the client's own brokerage account, connected through SnapTrade. Volaren publishes no public developer API; its surface is a consumer web and mobile application.
layout: provider
modified: '2026-12-24'
name: Volaren
nav: Providers
network: true
overview: 'Volaren is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment-Advice, Wealth Management, Fintech, and Artificial Intelligence.


  Volaren''s developer surface includes signup flow and 16 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Volaren Domain Security
  slug: volaren-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Volaren Vulnerability Disclosure
  slug: volaren-vulnerability-disclosure
  summary_line: contact published
slug: volaren
tags:
- Company
- Investment-Advice
- Wealth Management
- Fintech
- Artificial Intelligence
- Robo-Advisor
- Personal Finance
website: https://www.volaren.com
---
