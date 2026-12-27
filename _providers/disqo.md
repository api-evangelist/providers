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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://projects-api.audience.disqo.com
  baseurl_source: declared
  description: Create, list, retrieve, update and delete survey Projects and their Quotas against the DISQO panel, and manage the included-users, excluded-users and excluded-projects lists that drive recontact and w
  name: DISQO Audience Projects API
  slug: disqo-audience-projects-api
- description: Estimate the number of panelists — feasible completes — available for a given set of qualifications, country, device mix, length of interview and incidence rate before a project is created and fielded
  name: DISQO Audience Feasibility API
  slug: disqo-audience-feasibility-api
- description: List, retrieve and create client-specific custom screening questions that can be attached to a project as pre-screening qualifications beyond the standard DISQO panelist attribute library.
  name: DISQO Audience Custom Questions API
  slug: disqo-audience-custom-questions-api
- description: 'Validate an email address for co-registration flows — checks address format, whether the address already exists in the DISQO system, and optionally runs an Email Oversight verification. Authenticated '
  name: DISQO CoReg API
  slug: disqo-coreg-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.disqo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.disqo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.disqo.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.disqo.com/docs/audience-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.disqo.com/docs/audience-api/
- group: company
  title: ''
  type: Blog
  url: https://developer.disqo.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.disqo.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.disqo.com/legal/api-managed-services-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.disqo.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/disqo/postman/disqo-audience-api-postman.json
  title: ''
  type: Postman
  url: postman/disqo-audience-api-postman.json
- group: agent
  href: https://artifacts.apis.io/disqo/llms/disqo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/disqo-llms.txt
- group: auth
  href: https://artifacts.apis.io/disqo/authentication/disqo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/disqo-authentication.yml
- group: design
  href: https://artifacts.apis.io/disqo/conventions/disqo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/disqo-conventions.yml
- group: design
  href: https://artifacts.apis.io/disqo/errors/disqo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/disqo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/disqo/lifecycle/disqo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/disqo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/disqo/changelog/disqo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/disqo-changelog.yml
- group: start
  href: https://artifacts.apis.io/disqo/sandbox/disqo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/disqo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/disqo/data-model/disqo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/disqo-data-model.yml
- group: design
  href: https://artifacts.apis.io/disqo/conformance/disqo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disqo-conformance.yml
- group: build
  href: https://artifacts.apis.io/disqo/packages/disqo-packages.yml
  title: ''
  type: Packages
  url: packages/disqo-packages.yml
- group: auth
  href: https://artifacts.apis.io/disqo/security/disqo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disqo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/disqo/terms/disqo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/disqo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/disqo/privacy/disqo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/disqo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/disqo/eligibility/disqo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/disqo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/disqo/data-license/disqo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/disqo-data-license.yml
created: '2026-08-04'
description: DISQO is a Glendale, California consumer-insights and advertising-measurement company that operates a first-party, fully opted-in consumer panel and sells programmatic access to it. Its public API surface is the DISQO Audience API — a RESTful, HTTP Basic authenticated set of services for checking sample feasibility, creating and managing survey projects and quotas, attaching custom screening questions, and managing included/excluded panelist and project lists — plus a redirect/callback tracking contract that returns panelists to DISQO with an HMAC-SHA256 signed status. A separate CoReg API validates email addresses for co-registration flows. DISQO also sells Brand Lift, Outcomes Lift, Research Management and cross-platform ad measurement products on top of the same panel.
image: https://www.disqo.com/wp-content/uploads/2025/11/HomePage_Header.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.disqo.com over HTTP.
  name: DISQO MCP Server
  slug: disqo
modified: '2026-08-04'
name: DISQO
nav: Providers
network: true
overview: 'DISQO is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Audience Projects API, and 3 more. Tagged areas include Company, Audiences, Market Research, Surveys, and Consumer Insights.


  DISQO''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, changelog, and 18 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.46
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 67.0
    discoverability: 80.0
    operational_transparency: 14.3
  previous_composite: 30.5
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/disqo/disqo-2026-08-07T164402.png
security:
- kind: authentication
  name: DISQO Authentication
  slug: disqo-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: DISQO Domain Security
  slug: disqo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: disqo
tags:
- Company
- Audiences
- Market Research
- Surveys
- Consumer Insights
- Advertising Measurement
- Panel
- Brand Lift
- Data
- Analytics
website: https://www.disqo.com/
---
