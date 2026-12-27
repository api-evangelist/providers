---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: full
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
  score: 13.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Glia platform REST API. Serves operators, sites, engagements, queues and reporting resources over api.glia.com (US) and api.glia.eu (EU). Authentication is a bearer token minted from an API key id
  name: Glia REST API
  slug: glia-rest-api
- description: Glia Functions is a serverless JavaScript runtime (workerd) inside the Glia platform, with REST endpoints for functions, versions, deployments, logs, applets, a KV store and cron-style scheduled trigg
  name: Glia Functions API
  slug: glia-functions-api
- description: The public browser SDK for embedding Glia engagements into a web property - queueing for engagement, chat, media upgrades, screen sharing, CoBrowsing, visitor authentication, surveys and message cente
  name: Glia Visitor JS SDK
  slug: glia-visitor-js-sdk
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/glia/plans/glia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glia-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/salemove/glia-functions-tools/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/salemove/glia-functions-tools/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.glia.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.glia.com/glia-dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.glia.com/
- group: docs
  title: ''
  type: APIReference
  url: https://sdk-docs.glia.com/visitor-js-api/current/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salemove
- group: company
  title: ''
  type: Blog
  url: https://www.glia.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.glia.com/services-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.glia.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glia.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.glia.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glia.com/security-compliance/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glia.com/security-compliance/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.glia.com
- group: auth
  title: ''
  type: Security
  url: https://www.glia.com/security-bounty
- group: auth
  title: ''
  type: Compliance
  url: https://www.glia.com/security
- group: agent
  href: https://artifacts.apis.io/glia/llms/glia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glia-llms.txt
- group: build
  href: https://artifacts.apis.io/glia/packages/glia-packages.yml
  title: ''
  type: Packages
  url: packages/glia-packages.yml
- group: build
  href: https://artifacts.apis.io/glia/packages/glia-packages.yml
  title: ''
  type: SDKs
  url: packages/glia-packages.yml
- group: build
  href: https://artifacts.apis.io/glia/cli/glia-cli.yml
  title: ''
  type: CLI
  url: cli/glia-cli.yml
- group: agent
  href: https://artifacts.apis.io/glia/mcp/glia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glia-mcp.yml
- group: build
  href: https://artifacts.apis.io/glia/mcp/glia-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/glia-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/glia/authentication/glia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glia-authentication.yml
- group: design
  href: https://artifacts.apis.io/glia/conventions/glia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glia-conventions.yml
- group: design
  href: https://artifacts.apis.io/glia/conventions/glia-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/glia-conventions.yml
- group: design
  href: https://artifacts.apis.io/glia/errors/glia-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/glia-error-codes.yml
- group: design
  href: https://artifacts.apis.io/glia/lifecycle/glia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/glia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/glia/changelog/glia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/glia-changelog.yml
- group: design
  href: https://artifacts.apis.io/glia/conformance/glia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/glia/security/glia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/glia/security/glia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glia/security/glia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/glia-trust-center.yml
- group: design
  href: https://artifacts.apis.io/glia/components/glia-components.yml
  title: ''
  type: Components
  url: components/glia-components.yml
- group: design
  href: https://artifacts.apis.io/glia/data-model/glia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glia-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/glia/terms/glia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glia/privacy/glia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glia/compliance/glia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/glia-compliance.yml
- group: other
  href: https://artifacts.apis.io/glia/eligibility/glia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/glia/data-license/glia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glia-data-license.yml
created: '2026-08-04'
description: Glia (formerly SaleMove) is a digital customer service and applied-AI platform built for banks, credit unions and insurers, unifying chat, voice, video, messaging and CoBrowsing under what the company calls ChannelLess architecture. Its AI layer is packaged as Glia Banker (customer-facing AI agent), Glia CoPilot (real-time agent assist) and Glia Analyst (manager/QA AI), alongside Glia Voice. The developer surface is a REST API at api.glia.com with regional US/EU hosts, a public Visitor JS SDK for embedding engagements in web properties, native iOS/Android/Ionic widget SDKs published to CocoaPods and Maven Central, and Glia Functions - a workerd-based serverless JavaScript runtime with a first-party CLI and MCP server. Developer documentation is served from a Fern-hosted portal that requires a Glia account login, so no public OpenAPI is published.
finops:
- has_sources: true
  method: derived
  name: Glia Finops
  primary_unit: ''
  service_category: ''
  slug: glia-finops
  template: true
image: https://cdn.prod.website-files.com/680f1550811d9719bdbcf21b/680f7b6051475b02b05d75c6_logo.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 23 tools listed.
  name: Glia MCP Server
  slug: glia-functions-cli
modified: '2026-08-04'
name: Glia
nav: Providers
network: true
overview: 'Glia is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Contact Center, Banking, and Credit Union.


  Glia''s developer surface includes documentation, API reference, engineering blog, support, pricing, CLI, authentication, and 34 more developer resources.'
plans:
- name: Glia Plans Pricing
  plan_count: 0
  slug: glia-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.4
      score: 28.9
      weight: 0.15
    - against: base
      contribution: -0.23
      facet: open_source
      score: 34.9
      weight: 0.1
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.25
  coverage:
    artifact_dirs: 30
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.4
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 78.6
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 34.9
  previous_composite: 38.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glia/glia-2026-08-07T165740.png
security:
- kind: authentication
  name: Glia Authentication
  slug: glia-authentication
  summary_line: http/apiKey · 4 schemes
- kind: domain-security
  name: Glia Domain Security
  slug: glia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Glia Vulnerability Disclosure
  slug: glia-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Glia Trust Center
  slug: glia-trust-center
  summary_line: SOC 2 Type 2, PCI DSS, HIPAA/HITECH Type 1, CCPA
slug: glia
tags:
- Company
- Customer Service
- Contact Center
- Banking
- Credit Union
- Financial Services
- Conversational AI
- Voice
- Co-Browsing
- Serverless
website: https://www.glia.com
---
