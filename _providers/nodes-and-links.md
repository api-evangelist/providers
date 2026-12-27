---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Production API for the Nodes & Links project-controls platform, served from AWS API Gateway with OAuth bearer-token authentication. The full API reference is served inside the authenticated developer '
  name: Nodes & Links API
  slug: nodes-links-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://nodeslinks.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nodeslinks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nodeslinks.com/
- group: start
  title: ''
  type: SignUp
  url: https://nodeslinks.com/demo/
- group: company
  title: ''
  type: Blog
  url: https://nodeslinks.com/resources/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nodeslinks.com/licence-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nodeslinks.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nodes-links
- group: operate
  title: ''
  type: StatusPage
  url: https://nodesandlinks.statuspage.io/
- group: auth
  title: ''
  type: Compliance
  url: https://nodeslinks.com/security-faq/
- group: auth
  href: https://artifacts.apis.io/nodes-and-links/authentication/nodes-and-links-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nodes-and-links-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nodes-and-links/security/nodes-and-links-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodes-and-links-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nodes-and-links/security/nodes-and-links-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nodes-and-links-trust-center.yml
- group: design
  href: https://artifacts.apis.io/nodes-and-links/conformance/nodes-and-links-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nodes-and-links-conformance.yml
- group: design
  href: https://artifacts.apis.io/nodes-and-links/lifecycle/nodes-and-links-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nodes-and-links-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/nodes-and-links/llms/nodes-and-links-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodes-and-links-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nodes-and-links/terms/nodes-and-links-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nodes-and-links-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nodes-and-links/privacy/nodes-and-links-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nodes-and-links-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nodes-and-links/compliance/nodes-and-links-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nodes-and-links-compliance.yml
- group: other
  href: https://artifacts.apis.io/nodes-and-links/eligibility/nodes-and-links-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nodes-and-links-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nodes-and-links/data-license/nodes-and-links-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nodes-and-links-data-license.yml
created: '2026-07-17'
description: Nodes & Links is an AI-powered project management and project controls platform for the construction, engineering, and large capital-projects sector. It ingests and analyzes project schedules to surface schedule-integrity issues, delays, change control, progress, risk (including stress testing), resource, and earned-value-management insights, and lets schedulers, planners, project controllers, project managers, and executives interrogate their programs through natural-language queries grounded in expert project-controls logic. The company runs a production API at api.app.nodeslinks.com (AWS API Gateway, OAuth bearer-token access) with an authenticated developer portal, and is used by firms including Balfour Beatty, VINCI, DPR Construction, Turner & Townsend, and AECOM.
image: https://nodeslinks.com/wp-content/uploads/2025/02/HOMEPAGE.png
layout: provider
modified: '2026-07-20'
name: Nodes and Links
nav: Providers
network: true
overview: 'Nodes and Links is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Project Controls, Construction, and Scheduling.


  Nodes and Links'' developer surface includes documentation, signup flow, engineering blog, authentication, and 17 more developer resources.'
random_paper: 39
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 26.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 27.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nodes-and-links/nodes-and-links-2026-08-07T185424.png
security:
- kind: authentication
  name: Nodes and Links Authentication
  slug: nodes-and-links-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Nodes and Links Domain Security
  slug: nodes-and-links-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nodes and Links Trust Center
  slug: nodes-and-links-trust-center
  summary_line: ISO 27001, UK Cyber Essentials
slug: nodes-and-links
tags:
- Company
- Project Management
- Project Controls
- Construction
- Scheduling
- Artificial Intelligence
- Risk Analysis
- Earned Value Management
website: https://nodeslinks.com
---
