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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth 2.0 secured REST API (OpenAPI 3.1) for Brightflag's enterprise legal management platform. Includes a Reporting API to extract key datasets and a Matter Budget API, plus operations to search invo
  name: Brightflag API
  slug: brightflag-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://brightflag.com/press/
- group: company
  title: ''
  type: Website
  url: https://brightflag.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://enterprise.brightflag.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://help.brightflag.com/hc/en-us/categories/21136642887581-API
- group: docs
  title: ''
  type: APIReference
  url: https://enterprise.brightflag.com/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://help.brightflag.com/hc/en-us/articles/26006518363293-How-to-Get-an-API-Token-for-Brightflag
- group: operate
  title: ''
  type: Support
  url: https://help.brightflag.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brightflag
- group: start
  title: ''
  type: Login
  url: https://app.brightflag.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brightflag.com
- group: build
  title: ''
  type: Integrations
  url: https://brightflag.com/platform/integrations/
- group: auth
  title: ''
  type: Compliance
  url: https://brightflag.com/security/
- group: auth
  title: ''
  type: Security
  url: https://brightflag.com/security/
- group: auth
  href: https://artifacts.apis.io/brightflag/security/brightflag-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brightflag-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brightflag/security/brightflag-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brightflag-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brightflag/security/brightflag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightflag-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brightflag/authentication/brightflag-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brightflag-authentication.yml
- group: design
  href: https://artifacts.apis.io/brightflag/conventions/brightflag-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brightflag-conventions.yml
- group: design
  href: https://artifacts.apis.io/brightflag/conformance/brightflag-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brightflag-conformance.yml
- group: design
  href: https://artifacts.apis.io/brightflag/lifecycle/brightflag-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brightflag-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/brightflag/mcp/brightflag-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/brightflag-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brightflag/llms/brightflag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brightflag-llms.txt
- group: other
  href: https://artifacts.apis.io/brightflag/compliance/brightflag-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brightflag-compliance.yml
created: '2026-07-17'
description: Brightflag is an AI-first enterprise legal management (ELM) platform that helps corporate legal teams control legal spend, manage matters, benchmark outside counsel, and automate invoice review. Founded in 2014 and headquartered in Dublin with a New York presence, Brightflag combines patented AI for invoice review and spend classification with e-billing, matter management, vendor management, and reporting. For developers Brightflag exposes an OAuth 2.0 secured REST API (OpenAPI 3.1) — including a Reporting API for extracting key datasets and a Matter Budget API — to integrate legal operations data with ERP, payment, and enterprise systems. This profile was enriched from Brightflag's public developer documentation and help center.
image: https://brightflag.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Brightflag
nav: Providers
network: true
overview: 'Brightflag is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Operations, E-Billing, and Enterprise Legal Management.


  Brightflag''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, and 17 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 29.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.43
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 31.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightflag/brightflag-2026-07-25T203843.png
security:
- kind: authentication
  name: Brightflag Authentication
  slug: brightflag-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Brightflag Domain Security
  slug: brightflag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Brightflag Vulnerability Disclosure
  slug: brightflag-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Brightflag Trust Center
  slug: brightflag-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: brightflag
tags:
- Company
- Legal
- Legal Operations
- E-Billing
- Enterprise Legal Management
- Matter Management
- Reporting
- Artificial Intelligence
- Legal Tech
website: https://brightflag.com
---
