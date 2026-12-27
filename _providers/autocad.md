---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Core API for AutoCAD automation, drawing manipulation, and entity management.
  name: AutoCAD API
  slug: autocad-api
- description: Cloud-based API that enables running AutoCAD scripts, AutoLISP routines, and custom add-ins in the cloud to automate drawing creation, modification, and batch processing workflows at scale.
  name: AutoCAD Design Automation API
  slug: design-automation-api
- description: API for managing AutoCAD files, versions, and collaboration workflows.
  name: AutoCAD Data Management API
  slug: data-management-api
- description: API for translating AutoCAD design files into formats like SVF and SVF2 for rendering in the Viewer SDK, extracting metadata, object hierarchy, properties, and generating thumbnails.
  name: AutoCAD Model Derivative API
  slug: model-derivative-api
- description: API enabling applications to listen for and receive notifications when specific events occur in AutoCAD data and workflows, supporting event-driven architectures.
  name: AutoCAD Webhooks API
  slug: webhooks-api
- description: OAuth 2.0-based authentication API for securing access to AutoCAD and Autodesk Platform Services APIs, supporting both 2-legged and 3-legged authentication workflows.
  name: AutoCAD Authentication API
  slug: authentication-api
artifact_total: 36
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.autodesk.com/trust/overview
- group: auth
  title: ''
  type: Security
  url: https://www.autodesk.com/trust/security/vulnerability-disclosure-policy
- group: operate
  href: https://artifacts.apis.io/autocad/lifecycle/autocad-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/autocad-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/autocad/hosts/autocad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autocad-hosts.yml
- group: other
  href: https://artifacts.apis.io/autocad/vendors/autocad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autocad-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/autocad/plans/autocad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autocad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/autocad/rate-limits/autocad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autocad-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autocad/finops/autocad-finops.yml
  title: ''
  type: FinOps
  url: finops/autocad-finops.yml
- group: auth
  href: https://artifacts.apis.io/autocad/security/autocad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autocad-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/autocad/security/autocad-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autocad-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autocad/security/autocad-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autocad-trust-center.yml
- group: build
  href: https://artifacts.apis.io/autocad/packages/autocad-packages.yml
  title: ''
  type: Packages
  url: packages/autocad-packages.yml
- group: agent
  href: https://artifacts.apis.io/autocad/well-known/autocad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autocad-well-known.yml
- group: auth
  href: https://artifacts.apis.io/autocad/well-known/autocad-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autocad-security.txt
- group: auth
  href: https://artifacts.apis.io/autocad/scopes/autocad-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autocad-scopes.yml
- group: auth
  href: https://artifacts.apis.io/autocad/authentication/autocad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autocad-authentication.yml
- group: agent
  href: https://artifacts.apis.io/autocad/mcp/autocad-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autocad-mcp.yml
- group: design
  href: https://artifacts.apis.io/autocad/conformance/autocad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autocad-conformance.yml
- group: design
  href: https://artifacts.apis.io/autocad/lifecycle/autocad-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autocad-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/autocad/changelog/autocad-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autocad-changelog.yml
- group: design
  href: https://artifacts.apis.io/autocad/components/autocad-components.yml
  title: ''
  type: Components
  url: components/autocad-components.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/autodesk-platform-services/skills
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/autodeskautocad
- group: start
  title: ''
  type: Portal
  url: https://aps.autodesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aps.autodesk.com/developer/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://tutorials.autodesk.io/
- group: auth
  title: ''
  type: Authentication
  url: https://forge.autodesk.com/en/docs/oauth/v2/
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/autodesk-platform-services/aps-sdk-node
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/autodesk-platform-services/aps-sdk-net
- group: company
  title: ''
  type: Blog
  url: https://aps.autodesk.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autodesk-platform-services
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/autodesk-forge
- group: start
  title: ''
  type: Signup
  url: https://aps.autodesk.com/
- group: start
  title: ''
  type: Login
  url: https://manage.autodesk.com/home
- group: commercial
  title: ''
  type: Pricing
  url: https://aps.autodesk.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://health.autodesk.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autodesk.com/company/legal-notices-trademarks/terms-of-service-autodesk360-web-services/forge-platform-web-services-api-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autodesk.com/company/legal-notices-trademarks/privacy-statement
- group: operate
  title: ''
  type: ChangeLog
  url: https://aps.autodesk.com/topics/product-updates
- group: build
  title: ''
  type: CodeExamples
  url: https://aps.autodesk.com/code-samples
coverage:
  checked: '2026-12-07'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://aps.autodesk.com/en/docs/design-automation/v3
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: APIs for Autodesk AutoCAD, providing programmatic access to CAD design, drawing, and automation capabilities through Autodesk Platform Services (APS, formerly Forge) and desktop development environments including AutoLISP, ObjectARX, .NET, and JavaScript.
features:
- description: Run AutoCAD scripts and add-ins in the cloud for batch processing without local AutoCAD installation.
  name: Cloud-Based Design Automation
- description: Translate CAD files between formats and extract metadata for web-based viewing and analysis.
  name: 3D Model Translation
- description: Manage design file versions, revisions, and collaboration workflows through the Data Management API.
  name: File Version Management
- description: Receive real-time notifications when design files are created, updated, or shared.
  name: Event-Driven Webhooks
- description: Secure API access with 2-legged and 3-legged OAuth flows for application and user-level authorization.
  name: OAuth 2.0 Authentication
- description: Embed 2D and 3D design viewers in web applications with the Viewer SDK.
  name: Web-Based Viewer
finops:
- has_sources: false
  method: generated
  name: AutoCAD Finops
  primary_unit: request
  service_category: API
  slug: autocad-finops
  template: true
image: /assets/icons/autocad.png
integrations:
- description: Integration with ACC for construction project management and design coordination.
  name: Autodesk Construction Cloud
- description: Cloud-based BIM collaboration platform integration for construction workflows.
  name: BIM 360
- description: Interoperability with Revit for architectural design and BIM workflows.
  name: Revit
- description: Integration for 3D coordination, clash detection, and project review.
  name: Navisworks
- description: Data visualization integration for design analytics and project reporting.
  name: Power BI
layout: provider
mcp_servers:
- description: Remote MCP server at autodesk-platform-services.github.io.
  name: AutoCAD MCP Server
  slug: autocad-mcp-yml
modified: '2026-06-20'
name: AutoCAD
nav: Providers
network: true
overview: 'AutoCAD is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Modeling, Architecture, CAD, Design, and Drawing.


  AutoCAD''s developer surface includes authentication, changelog, developer portal, documentation, getting-started guide, engineering blog, Stack Overflow tag, and 33 more developer resources.'
plans:
- name: AutoCAD Plans Pricing
  plan_count: 3
  slug: autocad-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: AutoCAD Rate Limits
  slug: autocad-rate-limits
scopes:
- name: AutoCAD Scopes
  scope_count: 16
  slug: autocad-scopes
  summary_line: 16 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 43.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.98
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 64.4
    discoverability: 78.6
    operational_transparency: 57.1
  previous_composite: 48.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autocad/autocad-2026-06-20T172619.png
security:
- kind: authentication
  name: AutoCAD Authentication
  slug: autocad-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: AutoCAD Domain Security
  slug: autocad-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AutoCAD Vulnerability Disclosure
  slug: autocad-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AutoCAD Trust Center
  slug: autocad-trust-center
  summary_line: SOC 2, SOC 3, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, GDPR, FedRAMP, CSA STAR Level 1
skill_count: 5
skills:
- name: acad-arx-wizard
  slug: acad-arx-wizard
- name: acad-cuix-builder
  slug: acad-cuix-builder
- name: acad-dotnet
  slug: acad-dotnet
- name: aps-docs-portal
  slug: aps-docs-portal
- name: aps-mcp-server-gen
  slug: aps-mcp-server-gen
slug: autocad
tags:
- 3D Modeling
- Architecture
- CAD
- Design
- Drawing
- Engineering
use_cases:
- description: Generate construction drawings, floor plans, and engineering diagrams automatically using Design Automation API.
  name: Automated Drawing Generation
- description: Build collaborative design workflows with file sharing, version control, and real-time notifications.
  name: Design File Collaboration
- description: Process thousands of CAD files in the cloud for format conversion, data extraction, and quality checks.
  name: Batch File Processing
- description: Integrate Building Information Modeling data with enterprise systems for construction project management.
  name: BIM Integration
- description: Build custom AutoCAD plugins and extensions using ObjectARX, .NET, AutoLISP, or JavaScript APIs.
  name: Custom CAD Applications
website: https://aps.autodesk.com/
---
