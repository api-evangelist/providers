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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API Blueprint is a high-level API design language created by Apiary for designing and documenting web APIs. It uses a Markdown-based syntax that is human-readable and machine-parseable, enabling teams
  name: API Blueprint
  slug: api-blueprint
- baseURL: https://api.apiary.io
  baseurl_source: declared
  description: Apiary API exposes lists of APIs. Your authorization token grants access to private and public, personal and team API Projects.
  name: Apiary API List API
  slug: apiary-api-list-api
- baseURL: https://api.apiary.io
  baseurl_source: declared
  description: Apiary API uses Bearer Token Authorization (RFC 6750). Tokens are managed at https://login.apiary.io/tokens, or created, listed and deleted over this resource using Basic Authentication. This collecti
  name: Apiary Authentication API
  slug: apiary-authentication-api
- baseURL: https://api.apiary.io
  baseurl_source: declared
  description: 'Legacy API Blueprint utilities. These operations take the legacy `Authentication: Token <token>` header rather than `Authorization: Bearer`.'
  name: Apiary Blueprint API
  slug: apiary-blueprint-api
- baseURL: https://api.apiary.io
  baseurl_source: declared
  description: Apiary API exposes authorized user information. You may only get your own user information.
  name: Apiary User Information API
  slug: apiary-user-information-api
artifact_total: 33
common:
- group: commercial
  href: https://artifacts.apis.io/apiary/finops/apiary-finops.yml
  title: ''
  type: FinOps
  url: finops/apiary-finops.yml
- group: other
  href: https://artifacts.apis.io/apiary/overlays/apiary-apiary-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiary-apiary-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/apiary/authentication/apiary-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiary-authentication.yml
- group: build
  href: https://artifacts.apis.io/apiary/packages/apiary-packages.yml
  title: ''
  type: Packages
  url: packages/apiary-packages.yml
- group: build
  href: https://artifacts.apis.io/apiary/packages/apiary-packages.yml
  title: ''
  type: SDKs
  url: packages/apiary-packages.yml
- group: build
  href: https://artifacts.apis.io/apiary/cli/apiary-cli.yml
  title: ''
  type: CLI
  url: cli/apiary-cli.yml
- group: design
  href: https://artifacts.apis.io/apiary/components/apiary-components.yml
  title: ''
  type: Components
  url: components/apiary-components.yml
- group: design
  href: https://artifacts.apis.io/apiary/conventions/apiary-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apiary-conventions.yml
- group: design
  href: https://artifacts.apis.io/apiary/errors/apiary-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiary-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiary/data-model/apiary-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apiary-data-model.yml
- group: design
  href: https://artifacts.apis.io/apiary/lifecycle/apiary-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apiary-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/apiary/changelog/apiary-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apiary-changelog.yml
- group: design
  href: https://artifacts.apis.io/apiary/conformance/apiary-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiary-conformance.yml
- group: start
  href: https://artifacts.apis.io/apiary/sandbox/apiary-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apiary-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/apiary/plans/apiary-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiary-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apiary/rate-limits/apiary-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apiary-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/apiary/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/apiary/llms/apiary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiary-llms.txt
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apiaryio/api-blueprint/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apiaryio/api-blueprint/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/apiaryio/api-blueprint/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apiary/security/apiary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiary-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apiary-io
- group: company
  title: ''
  type: Website
  url: https://apiary.io
- group: docs
  title: ''
  type: Documentation
  url: https://help.apiary.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apiaryio
- group: company
  title: ''
  type: Blog
  url: https://blog.apiary.io
- group: commercial
  title: ''
  type: Pricing
  url: https://apiary.io/plans
- group: start
  title: ''
  type: Login
  url: https://login.apiary.io
- group: start
  title: ''
  type: Signup
  url: https://login.apiary.io/register
- group: operate
  title: ''
  type: Support
  url: https://help.apiary.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apiary.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apiary.io/tos
- group: operate
  title: ''
  type: ChangeLogRSS
  url: https://apiary.docs.apiary.io/feed
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.apiary.io/feed.xml
- group: commercial
  href: https://artifacts.apis.io/apiary/terms/apiary-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apiary-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apiary/eligibility/apiary-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apiary-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apiary/data-license/apiary-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apiary-data-license.yml
created: '2026-03-25'
description: Apiary is an API design and documentation platform, now part of Oracle Cloud Infrastructure. With 486,000+ users and 591,000+ APIs managed, it uses API Blueprint and Swagger/OpenAPI specifications to produce interactive API documentation, mock servers, automated testing, and collaborative API design workflows. Apiary enables teams to design APIs before writing code, generate documentation automatically, and validate implementations against specifications.
features:
- description: Native support for API Blueprint, a high-level Markdown-based API description language for collaborative design.
  name: API Blueprint Support
- description: Import and work with Swagger and OpenAPI specifications alongside API Blueprint documents.
  name: OpenAPI/Swagger Support
- description: Auto-generate interactive documentation from API specs with a built-in API console for live testing.
  name: Interactive API Documentation
- description: Instant mock servers generated from API specs allowing frontend development before backend is ready.
  name: Mock Servers
- description: Run automated tests against API implementations using Dredd, the open-source API testing framework.
  name: Automated API Testing
- description: Team-based API design with version history, commenting, and shared workspaces.
  name: Collaborative Workflows
- description: Apiary CLI for integrating API design and testing workflows into CI/CD pipelines.
  name: CLI Integration
- description: Maintains Dredd (testing), Gavel (validation), and API Blueprint as open-source projects.
  name: Open Source Tooling
finops:
- has_sources: true
  method: derived
  name: Apiary Finops
  primary_unit: ''
  service_category: ''
  slug: apiary-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apiary.png
json_schemas:
- name: Apiary Api List.Schema
  property_count: 1
  slug: apiary-api-list.schema
- name: Apiary Api Project Created.Schema
  property_count: 3
  slug: apiary-api-project-created.schema
- name: Apiary Error.Schema
  property_count: 1
  slug: apiary-error.schema
- name: Apiary Token List.Schema
  property_count: 1
  slug: apiary-token-list.schema
- name: Apiary Token.Schema
  property_count: 3
  slug: apiary-token.schema
- name: Apiary User.Schema
  property_count: 4
  slug: apiary-user.schema
layout: provider
modified: '2026-09-02'
name: Apiary
nav: Providers
network: true
overview: 'Apiary publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including API List API, Authentication API, Blueprint API, and 2 more. Tagged areas include API Blueprint, API Design, API Testing, Collaboration, and Design-First.


  The Apiary catalog on APIs.io includes 1 Spectral governance ruleset.


  Apiary''s developer surface includes authentication, CLI, changelog, sandbox, documentation, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Apiary Plans Pricing
  plan_count: 3
  slug: apiary-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Apiary Rate Limits
  slug: apiary-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Apiary API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: apiary-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: base
      contribution: -2.17
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.4
  coverage:
    artifact_dirs: 38
    catalog_earned: 65.5
    catalog_earned_first_party: 20.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 22.2
    developer_ergonomics: 71.5
    discoverability: 57.1
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 25.0
  previous_composite: 44.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apiary/apiary-2026-06-20T172227.png
security:
- kind: authentication
  name: Apiary Authentication
  slug: apiary-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Apiary Domain Security
  slug: apiary-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: apiary-fetch-api-description
  slug: apiary-fetch-api-description
  url: https://artifacts.apis.io/apiary/skills/apiary-fetch-api-description.md
- name: apiary-manage-authorization-tokens
  slug: apiary-manage-authorization-tokens
  url: https://artifacts.apis.io/apiary/skills/apiary-manage-authorization-tokens.md
- name: apiary-publish-api-description
  slug: apiary-publish-api-description
  url: https://artifacts.apis.io/apiary/skills/apiary-publish-api-description.md
slug: apiary
tags:
- API Blueprint
- API Design
- API Testing
- Collaboration
- Design-First
- Documentation
- Mock Servers
- Oracle
use_cases:
- description: Design APIs in API Blueprint or OpenAPI before writing code, enabling parallel frontend and backend development.
  name: Design-First API Development
- description: Automatically generate interactive API documentation from API specifications for developer consumption.
  name: API Documentation Generation
- description: Generate instant mock servers from specs to enable frontend development without a live backend.
  name: Mock Server Prototyping
- description: Validate API implementations against their specifications using Dredd to catch regressions.
  name: Contract Testing
- description: Collaborate on API design standards and review API changes in a shared workspace.
  name: Team API Governance
website: https://apiary.io
---
