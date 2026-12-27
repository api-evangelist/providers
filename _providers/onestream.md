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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RESTful JSON web service exposing OneStream Data Automation functions: Authentication, Data Management (ExecuteSequence, ExecuteStep), and Data Provider (ADO datasets from adapters, Cube Views, SQL, a'
  name: OneStream Web (REST) API
  slug: onestream-web-rest-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.onestream.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.onestream.com
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.onestream.com/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.onestream.com/docs/Content/REST%20API/REST%20API%20Overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.onestream.com/docs/Content/REST%20API/OneStream%20REST%20API%20Implementation.html
- group: operate
  title: ''
  type: Support
  url: https://www.onestream.com/support/
- group: operate
  title: ''
  type: Community
  url: https://community.onestreamsoftware.com/
- group: company
  title: ''
  type: Blog
  url: https://www.onestream.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OneStreamSoftware
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onestream.com/saas-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onestream.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://www.onestream.com/request-demo/
- group: other
  title: ''
  type: Marketplace
  url: https://solution-exchange.onestream.com/
- group: auth
  href: https://artifacts.apis.io/onestream/authentication/onestream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onestream-authentication.yml
- group: design
  href: https://artifacts.apis.io/onestream/conventions/onestream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onestream-conventions.yml
- group: design
  href: https://artifacts.apis.io/onestream/lifecycle/onestream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onestream-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/onestream/changelog/onestream-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onestream-changelog.yml
- group: design
  href: https://artifacts.apis.io/onestream/errors/onestream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onestream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onestream/conformance/onestream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onestream-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.onestream.com/
- group: auth
  href: https://artifacts.apis.io/onestream/security/onestream-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onestream-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/onestream/security/onestream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onestream-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/onestream/mcp/onestream-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/onestream-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onestream/llms/onestream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onestream-llms.txt
- group: other
  href: https://artifacts.apis.io/onestream/privacy/onestream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onestream-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onestream/compliance/onestream-compliance.yml
  title: ''
  type: Attestations
  url: compliance/onestream-compliance.yml
created: '2026-07-17'
description: OneStream is an enterprise finance platform that unifies financial and operational data into a single source of truth, spanning financial close and consolidation, planning, budgeting, forecasting and financial planning & analysis (FP&A), account reconciliation, and reporting. It applies AI and machine learning to automate core finance work so teams can focus on analysis and decision-making. For developers and integrators OneStream exposes the OneStream Web (REST) API — a client-agnostic JSON-over-HTTPS service with Authentication, Data Management, and Data Provider endpoints — secured with bearer tokens (Personal Access Tokens via OneStream IdentityServer, or OAuth 2.0 client_credentials through Microsoft Entra ID, Okta, or PingFederate) and extended through the Solution Exchange (MarketPlace, PartnerPlace, OpenPlace).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onestream.png
layout: provider
modified: '2026-07-20'
name: OneStream
nav: Providers
network: true
overview: 'OneStream is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Finance, Corporate Performance Management, and Financial Planning and Analysis.


  OneStream''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 19 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 32.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 34.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onestream/onestream-2026-08-07T190345.png
security:
- kind: authentication
  name: OneStream Authentication
  slug: onestream-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: OneStream Domain Security
  slug: onestream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OneStream Trust Center
  slug: onestream-trust-center
  summary_line: SOC 1, SOC 2 Type II, ISO 27001, FedRAMP ATO, CSA CAIQ / STAR, NIST 800-53 (aligned)
slug: onestream
tags:
- Company
- Software
- Finance
- Corporate Performance Management
- Financial Planning and Analysis
- Financial Close
- Consolidation
- Enterprise
website: https://www.onestream.com
---
