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
  band: human-only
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
    error_semantics: derived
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for automating Parallels Remote Application Server (RAS) — infrastructure, sites, secure gateways, RD session hosts, cloud providers, publishing, policies and licensing. Served by the self-ho
  name: Parallels RAS REST API
  slug: parallels-ras-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: http://www.parallels.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.parallels.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parallels.com/landing/ras-rest-api-guide
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parallels.com/landing/ras-rest-api-guide/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parallels.com/landing/ras-rest-api-guide
- group: operate
  title: ''
  type: Support
  url: https://www.parallels.com/products/ras/support/
- group: company
  title: ''
  type: Blog
  url: https://www.parallels.com/blogs/ras/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Parallels
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parallels.com/products/ras/buy/
- group: start
  title: ''
  type: SignUp
  url: https://www.parallels.com/products/ras/trial/
- group: start
  title: ''
  type: Login
  url: https://my.parallels.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parallels.com/about/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parallels.com/about/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/parallels-swsoft/authentication/parallels-swsoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parallels-swsoft-authentication.yml
- group: design
  href: https://artifacts.apis.io/parallels-swsoft/conventions/parallels-swsoft-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parallels-swsoft-conventions.yml
- group: design
  href: https://artifacts.apis.io/parallels-swsoft/lifecycle/parallels-swsoft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parallels-swsoft-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/parallels-swsoft/packages/parallels-swsoft-packages.yml
  title: ''
  type: Packages
  url: packages/parallels-swsoft-packages.yml
- group: build
  href: https://artifacts.apis.io/parallels-swsoft/packages/parallels-swsoft-packages.yml
  title: ''
  type: SDKs
  url: packages/parallels-swsoft-packages.yml
- group: design
  href: https://artifacts.apis.io/parallels-swsoft/errors/parallels-swsoft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parallels-swsoft-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parallels-swsoft/conformance/parallels-swsoft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parallels-swsoft-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parallels-swsoft/mcp/parallels-swsoft-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/parallels-swsoft-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parallels-swsoft/llms/parallels-swsoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parallels-swsoft-llms.txt
- group: auth
  href: https://artifacts.apis.io/parallels-swsoft/security/parallels-swsoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallels-swsoft-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/parallels-swsoft/terms/parallels-swsoft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parallels-swsoft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parallels-swsoft/privacy/parallels-swsoft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parallels-swsoft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parallels-swsoft/eligibility/parallels-swsoft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parallels-swsoft-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/parallels-swsoft/data-license/parallels-swsoft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parallels-swsoft-data-license.yml
created: '2026-07-17'
description: Parallels is a virtualization and remote-access software company, originally founded as SWSoft in 1999 and renamed Parallels in 2008 (now part of Alludo/Corel). Its flagship enterprise product, Parallels Remote Application Server (RAS), delivers virtual apps and desktops and exposes a public REST API plus a PowerShell SDK (RASAdmin) for automating farm administration — sites, secure gateways, RD session hosts, cloud providers (Azure/AVD, AWS EC2, Hyper-V, VMware, Nutanix), publishing, policies and licensing. The RAS REST API is served by the customer's self-hosted RAS server (default TCP port 20443) and authenticated with a session token obtained via api/session/logon.
image: https://www.parallels.com/fileadmin/images/logo/parallels-logo.svg
layout: provider
modified: '2026-07-20'
name: Parallels (SWSoft)
nav: Providers
network: true
overview: 'Parallels (SWSoft) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtualization, Remote Desktop, Application Delivery, and Cloud Infrastructure.


  Parallels (SWSoft)''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 20 more developer resources.'
random_paper: 3
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 30.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.69
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 31.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parallels-swsoft/parallels-swsoft-2026-08-07T191426.png
security:
- kind: authentication
  name: Parallels (SWSoft) Authentication
  slug: parallels-swsoft-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Parallels (SWSoft) Domain Security
  slug: parallels-swsoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parallels-swsoft
tags:
- Company
- Virtualization
- Remote Desktop
- Application Delivery
- Cloud Infrastructure
- VDI
- Automation
- REST API
website: http://www.parallels.com/
---
