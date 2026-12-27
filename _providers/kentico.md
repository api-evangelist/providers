---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Auto-generated GraphQL API endpoint for each headless channel in Xperience by Kentico. Supports querying content items with filtering, sorting, pagination, linked items, language variants, taxonomy ta
  name: Kentico Headless GraphQL API
  slug: kentico-headless-graphql-api
- description: Built-in REST service for reading, creating, updating, and deleting pages and CMS objects within Xperience by Kentico. Requests use HTTP Basic authentication with Base64-encoded credentials or hash pa
  name: Kentico Management REST API
  slug: kentico-management-rest-api
- description: Server-side .NET API for content item queries, object queries, file system operations, and database access within Xperience by Kentico applications. Includes ContentRetriever API, ObjectQuery API, Fil
  name: Kentico .NET Content API
  slug: kentico-dotnet-content-api
- description: HTTP API for the Kentico SaaS control plane. Uploads a deployment ZIP package to an Xperience Portal project environment so CI/CD pipelines can deploy without using the Portal UI. Authenticated with a
  name: Xperience Portal API
  slug: kentico-xperience-portal-api
- description: Preview REST management API exposed by an Xperience by Kentico application at the kentico-api/management path once the Kentico.Xperience.ManagementApi package is installed and AddKenticoManagementApi(
  name: Xperience by Kentico Management API
  slug: kentico-management-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/kentico/hosts/kentico-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kentico-hosts.yml
- group: other
  href: https://artifacts.apis.io/kentico/vendors/kentico-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kentico-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.kentico.com/discover/glossary/webhook
- group: company
  title: ''
  type: Newsroom
  url: https://www.kentico.com/discover/newsroom
- group: auth
  href: https://artifacts.apis.io/kentico/security/kentico-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kentico-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kentico/security/kentico-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kentico-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kentico/security/kentico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kentico-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kentico.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kentico.com/documentation/developers-and-admins/api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Kentico
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kenticosoftware
- group: company
  title: ''
  type: Blog
  url: https://www.kentico.com/discover/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kentico.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xperience-portal.com
- group: other
  title: ''
  type: X
  url: https://x.com/kentico
- group: commercial
  href: https://artifacts.apis.io/kentico/plans/kentico-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kentico-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kentico/rate-limits/kentico-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kentico-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kentico/finops/kentico-finops.yml
  title: ''
  type: FinOps
  url: finops/kentico-finops.yml
- group: agent
  href: https://artifacts.apis.io/kentico/mcp/kentico-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kentico-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kentico/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kentico/llms/kentico-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kentico-llms.txt
- group: build
  href: https://artifacts.apis.io/kentico/packages/kentico-packages.yml
  title: ''
  type: Packages
  url: packages/kentico-packages.yml
- group: build
  href: https://artifacts.apis.io/kentico/packages/kentico-packages.yml
  title: ''
  type: SDKs
  url: packages/kentico-packages.yml
- group: build
  href: https://artifacts.apis.io/kentico/cli/kentico-cli.yml
  title: ''
  type: CLI
  url: cli/kentico-cli.yml
- group: design
  href: https://artifacts.apis.io/kentico/components/kentico-components.yml
  title: ''
  type: Components
  url: components/kentico-components.yml
- group: agent
  href: https://artifacts.apis.io/kentico/well-known/kentico-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kentico-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kentico/well-known/kentico-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kentico-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.kentico.com/vulnerability-disclosure-program
- group: auth
  href: https://artifacts.apis.io/kentico/authentication/kentico-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kentico-authentication.yml
- group: design
  href: https://artifacts.apis.io/kentico/conventions/kentico-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kentico-conventions.yml
- group: design
  href: https://artifacts.apis.io/kentico/errors/kentico-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kentico-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kentico/lifecycle/kentico-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kentico-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.kentico.com/documentation/developers-and-admins/installation/support-policy
- group: operate
  href: https://artifacts.apis.io/kentico/changelog/kentico-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kentico-changelog.yml
- group: design
  href: https://artifacts.apis.io/kentico/conformance/kentico-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kentico-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kentico.com/
- group: design
  href: https://artifacts.apis.io/kentico/data-model/kentico-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kentico-data-model.yml
- group: start
  href: https://artifacts.apis.io/kentico/sandbox/kentico-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kentico-sandbox.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kentico.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-reference.kentico.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kentico.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.kentico.com/customers/supportcenter
- group: operate
  title: ''
  type: Community
  url: https://community.kentico.com
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.kentico.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kentico
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kentico.com/end-user-license-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kentico.com/privacy-policy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/kentico
- group: commercial
  href: https://artifacts.apis.io/kentico/terms/kentico-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kentico-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kentico/privacy/kentico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kentico-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/kentico/deprecation/kentico-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/kentico-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/kentico/eligibility/kentico-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kentico-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kentico/data-license/kentico-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kentico-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kentico/xperience-by-kentico-kenticopilot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kentico/xperience-by-kentico-component-registry
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kentico/xperience-by-kentico-virtual-inbox
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kentico/xperience-by-kentico-labs-e2e-testing
created: '2026-06-13'
description: Kentico is an enterprise .NET CMS and digital experience platform offering REST and GraphQL APIs for managing web content, e-commerce, digital marketing, and personalization. Xperience by Kentico provides headless channel GraphQL endpoints auto-generated per channel, a content item .NET API, file storage APIs supporting Azure Blob and Amazon S3, and a management REST service for CRUD operations on CMS objects. The platform supports ASP.NET Core with channel-based licensing covering website, email, and headless channels.
finops:
- has_sources: true
  method: derived
  name: Kentico Finops
  primary_unit: ''
  service_category: ''
  slug: kentico-finops
  template: true
graphqls:
- description: Xperience by Kentico provides a per-channel headless GraphQL API whose schema is **auto-generated** at runtime from the content types configured in each headless channel. There is no single static sch
  name: Kentico Xperience GraphQL API
  slug: kentico-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kentico.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.kentico.com; 2 tools listed.
  name: Kentico MCP Server
  slug: kentico-mcp-yml
modified: '2026-08-13'
name: Kentico
nav: Providers
network: true
overview: 'Kentico is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Content Management, Digital Experience Platform, GraphQL, and REST.


  Kentico''s developer surface includes documentation, engineering blog, pricing, CLI, authentication, changelog, sandbox, and 50 more developer resources.'
plans:
- name: Kentico Plans Pricing
  plan_count: 0
  slug: kentico-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Kentico Rate Limits
  slug: kentico-rate-limits
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 54.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.54
  coverage:
    artifact_dirs: 38
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 33.3
    developer_ergonomics: 82.6
    discoverability: 91.7
    operational_transparency: 61.9
  previous_composite: 57.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kentico/kentico-2026-06-20T183955.png
security:
- kind: authentication
  name: Kentico Authentication
  slug: kentico-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Kentico Domain Security
  slug: kentico-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kentico Vulnerability Disclosure
  slug: kentico-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kentico Trust Center
  slug: kentico-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 25
skills:
- name: automation-action
  slug: kentico-digital-experience-automation-action
  url: https://artifacts.apis.io/kentico/skills/kentico-digital-experience-automation-action.md
- name: automation-condition
  slug: kentico-digital-experience-automation-condition
  url: https://artifacts.apis.io/kentico/skills/kentico-digital-experience-automation-condition.md
- name: automation-trigger
  slug: kentico-digital-experience-automation-trigger
  url: https://artifacts.apis.io/kentico/skills/kentico-digital-experience-automation-trigger.md
- name: migrate-code-component
  slug: kentico-kx13-migration-migrate-code-component
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-code-component.md
- name: migrate-code-global
  slug: kentico-kx13-migration-migrate-code-global
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-code-global.md
- name: migrate-code-page-visual
  slug: kentico-kx13-migration-migrate-code-page-visual
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-code-page-visual.md
- name: migrate-code-page-widgets
  slug: kentico-kx13-migration-migrate-code-page-widgets
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-code-page-widgets.md
- name: migrate-code-page
  slug: kentico-kx13-migration-migrate-code-page
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-code-page.md
- name: migrate-content-appsettings
  slug: kentico-kx13-migration-migrate-content-appsettings
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-content-appsettings.md
- name: migrate-content-audit
  slug: kentico-kx13-migration-migrate-content-audit
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-content-audit.md
- name: migrate-content-classes
  slug: kentico-kx13-migration-migrate-content-classes
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-content-classes.md
- name: migrate-content-eval
  slug: kentico-kx13-migration-migrate-content-eval
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-content-eval.md
- name: migrate-content-fields
  slug: kentico-kx13-migration-migrate-content-fields
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-content-fields.md
- name: migrate-content-items
  slug: kentico-kx13-migration-migrate-content-items
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-content-items.md
- name: migrate-content-plan
  slug: kentico-kx13-migration-migrate-content-plan
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-content-plan.md
- name: migrate-content-run
  slug: kentico-kx13-migration-migrate-content-run
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-content-run.md
- name: migrate-content-widgets
  slug: kentico-kx13-migration-migrate-content-widgets
  url: https://artifacts.apis.io/kentico/skills/kentico-kx13-migration-migrate-content-widgets.md
- name: cd-repository-configure
  slug: kentico-project-lifecycle-cd-repository-configure
  url: https://artifacts.apis.io/kentico/skills/kentico-project-lifecycle-cd-repository-configure.md
- name: update-xperience
  slug: kentico-project-lifecycle-update-xperience
  url: https://artifacts.apis.io/kentico/skills/kentico-project-lifecycle-update-xperience.md
- name: agentify
  slug: kentico-web-development-agentify
  url: https://artifacts.apis.io/kentico/skills/kentico-web-development-agentify.md
- name: content-retrieval
  slug: kentico-web-development-content-retrieval
  url: https://artifacts.apis.io/kentico/skills/kentico-web-development-content-retrieval.md
- name: design-to-content
  slug: kentico-web-development-design-to-content
  url: https://artifacts.apis.io/kentico/skills/kentico-web-development-design-to-content.md
- name: design-validation
  slug: kentico-web-development-design-validation
  url: https://artifacts.apis.io/kentico/skills/kentico-web-development-design-validation.md
- name: page-builder-structure
  slug: kentico-web-development-page-builder-structure
  url: https://artifacts.apis.io/kentico/skills/kentico-web-development-page-builder-structure.md
slug: kentico
tags:
- CMS
- Content Management
- Digital Experience Platform
- GraphQL
- REST
- .NET
- Headless
- E-Commerce
- Digital Marketing
- Personalization
- Headless CMS
website: https://www.kentico.com
---
