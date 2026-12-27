---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The production API host that backs the JobGet mobile applications and employer web experience. The host is publicly reachable over HTTPS and returns a structured RFC 9457 application/problem+json erro
  name: JobGet Platform API
  slug: platform-api
- description: A Model Context Protocol endpoint served from JobGet's own blog host at https://blog.jobget.com/_api/mcp and advertised in JobGet's published llms.txt. It is the Wix Site MCP server provided by the un
  name: JobGet Site MCP Server
  slug: site-mcp
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/jobget/security/jobget-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobget-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jobget.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/jobget_stock/
- group: company
  title: ''
  type: About
  url: https://www.jobget.com/about
- group: company
  title: ''
  type: Blog
  url: https://blog.jobget.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.jobget.com/blog-feed.xml
- group: operate
  title: ''
  type: Support
  url: https://support.jobget.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jobget.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://jobget.com/hire
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jobget.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jobget.com/privacy-policy
- group: other
  title: ''
  type: Accessibility
  url: https://www.jobget.com/accessibility-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jobgetapp
- group: company
  title: ''
  type: Press
  url: https://www.jobget.com/press
- group: company
  title: ''
  type: Careers
  url: https://jobget.notion.site/jobget/Careers-Join-JobGet-c7dce8e7d9b9404c91352381fc8d3fed
- group: other
  title: ''
  type: Enterprise
  url: https://www.jobget.com/employer
- group: agent
  href: https://artifacts.apis.io/jobget/llms/jobget-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobget-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobget/mcp/jobget-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobget-mcp.yml
- group: build
  href: https://artifacts.apis.io/jobget/packages/jobget-packages.yml
  title: ''
  type: Packages
  url: packages/jobget-packages.yml
- group: auth
  href: https://artifacts.apis.io/jobget/authentication/jobget-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobget-authentication.yml
- group: design
  href: https://artifacts.apis.io/jobget/conventions/jobget-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jobget-conventions.yml
- group: design
  href: https://artifacts.apis.io/jobget/errors/jobget-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobget-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobget/conformance/jobget-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobget-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/jobget/terms/jobget-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jobget-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jobget/privacy/jobget-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jobget-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jobget/eligibility/jobget-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jobget-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jobget/ai-preferences/jobget-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jobget-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jobget/data-license/jobget-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jobget-data-license.yml
created: '2026-08-04'
description: JobGet is a Boston, Massachusetts based hourly and frontline hiring network that operates a mobile-first job marketplace for workers in food service, retail, hospitality, healthcare, warehousing and trucking. Job seekers build a profile in the JobGet app, receive AI matched recommendations from the JobGenie assistant, apply with one tap, and message or interview with hiring managers directly in the app. On the employer side JobGet sells SMB self-serve job posting and an enterprise suite (SpendSmart budget reallocation, HireReady screening and interview scheduling, and Network Access) that plugs into existing applicant tracking systems including Workday, Greenhouse, ADP, UKG, SAP SuccessFactors, SmartRecruiters, Bullhorn and Fountain. Through its acquisitions of Snagajob, Seasoned and Foh&Boh the company reaches a stated network of 100M+ everyday workers. JobGet publishes no public developer portal, API documentation or machine-readable API specification; its production API host
  api.jobget.com is publicly reachable but undocumented, and ATS connectivity is delivered as a managed integration rather than a self-serve API.
image: https://jobget.com/jobget-logo-purple.svg
layout: provider
mcp_servers:
- description: Remote MCP server at blog.jobget.com over HTTP; 10 tools listed.
  name: JobGet MCP Server
  slug: jobget-site-mcp
modified: '2026-08-04'
name: JobGet
nav: Providers
network: true
overview: 'JobGet is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Hiring, and Human Resources.


  JobGet''s developer surface includes engineering blog, support, pricing, signup flow, authentication, and 23 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.02
      facet: regulatory
      mean: 18.8
      score: 18.7
      weight: 0.15
    base: 24.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 4.8
  previous_composite: 24.4
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobget/jobget-2026-08-07T171009.png
security:
- kind: authentication
  name: JobGet Authentication
  slug: jobget-authentication
  summary_line: visitor-token · 1 scheme
- kind: domain-security
  name: JobGet Domain Security
  slug: jobget-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: jobget
tags:
- Company
- Job
- Recruiting
- Hiring
- Human Resources
- Talent Acquisition
- Job Search
- Hourly Work
- Applicant Tracking
- Marketplace
- Mobile
website: https://www.jobget.com/
---
