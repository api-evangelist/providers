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
  type: Website
  url: https://compstak.com
- group: other
  title: ''
  type: API
  url: https://compstak.com/data-api
- group: company
  title: ''
  type: Blog
  url: https://compstak.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/compstak
- group: start
  title: ''
  type: SignUp
  url: https://compstak.com/home/get-started
- group: start
  title: ''
  type: Login
  url: https://enterprise.compstak.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://compstak.com/legal#TermsOfUse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compstak.com/legal#PrivacyPolicy
- group: auth
  href: https://artifacts.apis.io/compstak/security/compstak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compstak-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/compstak/llms/compstak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compstak-llms.txt
- group: commercial
  href: https://artifacts.apis.io/compstak/terms/compstak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compstak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compstak/eligibility/compstak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compstak-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compstak/ai-preferences/compstak-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compstak-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compstak/data-license/compstak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compstak-data-license.yml
created: '2026-07-17'
description: CompStak is a commercial real estate (CRE) data platform, founded in 2012, that crowdsources and verifies lease comps, sale comps, loan data, and property data from a network of tens of thousands of brokers and appraisers across US markets. Its products include CompStak One (an all-in-one CRE data platform), CompStak Exchange, CompStak AI, and a contact-sales Data API offering Market Insights, Property Insights, Space Insights, and Property Standardization. CompStak was surfaced as a portfolio company of 500 Global and Canaan Partners and added to the API Evangelist network. Its developer surface is enterprise/contact-sales only — there is no public self-serve developer portal, OpenAPI specification, SDK, or API reference.
image: https://compstak.com/wp-content/uploads/2024/11/big-homepage-image-6-margins-1024x665.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.compstak.com over HTTP.
  name: Compstak MCP Server
  slug: compstak
modified: '2026-07-18'
name: Compstak
nav: Providers
network: true
overview: 'Compstak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Real Estate, Real Estate Data, CRE, and Lease Comps.


  Compstak''s developer surface includes engineering blog, signup flow, and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.91
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 13.9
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
screenshot: https://apis.io/screenshots/compstak/compstak-2026-07-25T210205.png
security:
- kind: domain-security
  name: Compstak Domain Security
  slug: compstak-domain-security
  summary_line: TLSv1.3 · DMARC
slug: compstak
tags:
- Company
- Commercial Real Estate
- Real Estate Data
- CRE
- Lease Comps
- Sale Comps
- Property Data
- Market Intelligence
- Data
website: https://compstak.com
---
