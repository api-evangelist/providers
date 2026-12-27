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
    agentic_access: derived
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
    openapi_examples: verified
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Stoplight Agentic Access
  operation_count: 5
  slug: stoplight-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- description: 'Stoplight Platform is a SaaS collaborative API design and documentation management tool providing a visual editor for OpenAPI specifications, interactive hosted documentation, automatic mock servers, '
  name: Stoplight Platform
  slug: stoplight-platform
- description: 'Prism is an open-source HTTP mock and proxy server that turns any OpenAPI v2/v3 or Postman Collection file into a realistic API server with mocking, transformations, and validations. Enables frontend '
  name: Stoplight Prism
  slug: prism
- description: Spectral is an open-source JSON and YAML linter for creating automated API style guides and governance rulesets. Provides built-in support for OpenAPI v3.1, v3.0, and v2.0, Arazzo v1.0, and AsyncAPI v
  name: Stoplight Spectral
  slug: spectral
- description: Elements is an open-source toolkit for building beautiful, interactive API documentation from OpenAPI specifications using embeddable React or Web Components. Provides highly customizable, interactive
  name: Stoplight Elements
  slug: elements
- description: Stoplight Studio is the visual API design and technical writing editor included in the Stoplight Platform. Provides a form-based editor for creating and editing OpenAPI v2 and v3 specifications with f
  name: Stoplight Studio
  slug: studio
- description: The Stoplight CLI enables programmatic linting of API descriptions and pushing analysis results to the Stoplight Platform from CI/CD pipelines. Supports analyzing local projects, running Spectral rule
  name: Stoplight CLI
  slug: cli
- baseURL: https://api.stoplight.io/v1
  baseurl_source: declared
  description: The Versions API from Stoplight — 5 operation(s) for versions.
  name: Stoplight Versions API
  phrasing_intents:
  - id: POST_versions-publish-anon
    intent: Publish API docs anonymously to api-docs.io
    question: Can I publish a Swagger or RAML spec as public docs without a Stoplight account?
  - id: GET_versions-versionId-export-format
    intent: Export an API version as OpenAPI, RAML or Stoplight
    question: How do I download my Stoplight API version as an OpenAPI YAML file?
  - id: PUT_versions-versionId-import
    intent: Import a spec into an existing API version
    question: How do I sync my externally maintained Swagger file into an existing Stoplight version?
  - id: POST_versions-versionId-publish
    intent: Re-publish docs for an API version
    question: Can my CI pipeline automatically re-publish the docs after I import a new spec?
  - id: PUT_versions-versionId-unpublish
    intent: Unpublish the docs for an API version
    question: Can I take down the published documentation for one API version?
  phrasing_ops: 5
  slug: stoplight-versions-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/stoplight/llms/stoplight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stoplight-llms.txt
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/stoplightio/style-guides-rulebook-series/blob/454313097a63c60c1d5667923546e5d73d7b4568/.spectral.json
- group: agent
  href: https://artifacts.apis.io/stoplight/agentic-access/stoplight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stoplight-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stoplight/rules/stoplight-rules.yml
  title: ''
  type: Spectral
  url: rules/stoplight-rules.yml
- group: design
  href: https://artifacts.apis.io/stoplight/rules/stoplight-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/stoplight-jsonschema-spectral-rules.yml
- group: operate
  href: https://artifacts.apis.io/stoplight/lifecycle/stoplight-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/stoplight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stoplight/errors/stoplight-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/stoplight-error-codes.yml
- group: other
  href: https://artifacts.apis.io/stoplight/hosts/stoplight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stoplight-hosts.yml
- group: other
  href: https://artifacts.apis.io/stoplight/vendors/stoplight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stoplight-vendors.yml
- group: other
  href: https://artifacts.apis.io/stoplight/vendor-facets/stoplight-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/stoplight-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://stoplight.io/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/stoplightio/prism/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/stoplightio/prism/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/stoplightio/prism/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/stoplightio/prism/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/stoplightio/prism/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/stoplight/security/stoplight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stoplight-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://stoplight.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stoplight.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://stoplight.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.stoplight.io/
- group: company
  title: ''
  type: About
  url: https://stoplight.io/about
- group: operate
  title: ''
  type: Support
  url: https://support.stoplight.io/
- group: operate
  title: ''
  type: Contact
  url: https://stoplight.io/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://stoplight.status.smartbear.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stoplight.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stoplight.io/terms
- group: auth
  title: ''
  type: Security
  url: https://stoplight.io/security-practices
- group: start
  title: ''
  type: SignUp
  url: https://stoplight.io/welcome
- group: start
  title: ''
  type: Login
  url: https://stoplight.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stoplightio
- group: other
  title: ''
  type: OpenSource
  url: https://stoplight.io/open-source
- group: start
  title: ''
  type: GettingStarted
  url: https://stoplight.io/api-development-guide
- group: other
  title: ''
  type: Solutions
  url: https://stoplight.io/solutions
- group: other
  title: ''
  type: CaseStudies
  url: https://stoplight.io/case-studies
- group: learn
  title: ''
  type: Webinars
  url: https://stoplight.io/webinars
- group: docs
  title: ''
  type: Guides
  url: https://stoplight.io/guides
- group: company
  title: ''
  type: Press
  url: https://stoplight.io/press
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/stoplight
- group: other
  title: ''
  type: APIGovernance
  url: https://stoplight.io/api-governance
- group: docs
  title: ''
  type: APIDocumentation
  url: https://stoplight.io/api-documentation
- group: build
  title: ''
  type: Integrations
  url: https://stoplight.io/integrations
- group: other
  title: ''
  type: ParentCompany
  url: https://smartbear.com/
- group: docs
  href: https://artifacts.apis.io/stoplight/openapi/_original/stoplight-platform-v1-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/stoplight-platform-v1-openapi.yml
- group: other
  href: https://artifacts.apis.io/stoplight/overlays/stoplight-platform-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stoplight-platform-v1-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/stoplight/authentication/stoplight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stoplight-authentication.yml
- group: design
  href: https://artifacts.apis.io/stoplight/errors/stoplight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stoplight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stoplight/errors/stoplight-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/stoplight-error-codes.yml
- group: design
  href: https://artifacts.apis.io/stoplight/conventions/stoplight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stoplight-conventions.yml
- group: design
  href: https://artifacts.apis.io/stoplight/data-model/stoplight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stoplight-data-model.yml
- group: build
  href: https://artifacts.apis.io/stoplight/packages/stoplight-packages.yml
  title: ''
  type: Packages
  url: packages/stoplight-packages.yml
- group: build
  href: https://artifacts.apis.io/stoplight/packages/stoplight-packages.yml
  title: ''
  type: SDKs
  url: packages/stoplight-packages.yml
- group: build
  href: https://artifacts.apis.io/stoplight/cli/stoplight-cli.yml
  title: ''
  type: CLI
  url: cli/stoplight-cli.yml
- group: design
  href: https://artifacts.apis.io/stoplight/components/stoplight-components.yml
  title: ''
  type: Components
  url: components/stoplight-components.yml
- group: start
  href: https://artifacts.apis.io/stoplight/sandbox/stoplight-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stoplight-sandbox.yml
- group: design
  href: https://artifacts.apis.io/stoplight/lifecycle/stoplight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stoplight-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/stoplight/changelog/stoplight-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stoplight-changelog.yml
- group: design
  href: https://artifacts.apis.io/stoplight/conformance/stoplight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stoplight-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://smartbear.com/security/
- group: auth
  href: https://artifacts.apis.io/stoplight/security/stoplight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stoplight-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stoplight/security/stoplight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stoplight-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/stoplight/plans/stoplight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stoplight-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stoplight/rate-limits/stoplight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stoplight-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stoplight/finops/stoplight-finops.yml
  title: ''
  type: FinOps
  url: finops/stoplight-finops.yml
- group: design
  href: https://artifacts.apis.io/stoplight/vocabulary/stoplight-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stoplight-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stoplight/rules/stoplight-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/stoplight-jsonschema-spectral-rules.yml
- group: docs
  href: https://artifacts.apis.io/stoplight/json-schema/stoplight-spectral-ruleset-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stoplight-spectral-ruleset-schema.json
- group: design
  href: https://artifacts.apis.io/stoplight/json-structure/stoplight-spectral-ruleset-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/stoplight-spectral-ruleset-structure.json
- group: design
  href: https://artifacts.apis.io/stoplight/json-ld/stoplight-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stoplight-context.jsonld
- group: agent
  href: https://artifacts.apis.io/stoplight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Community
  url: https://community.smartbear.com/category/stoplight/discussions/stoplight
- group: commercial
  href: https://artifacts.apis.io/stoplight/terms/stoplight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stoplight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stoplight/eligibility/stoplight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stoplight-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/stoplight/data-license/stoplight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stoplight-data-license.yml
created: '2026-03-03'
description: Stoplight is a collaborative, design-first API platform providing a visual editor for OpenAPI specifications, interactive hosted documentation, automatic mock servers, API style guides and governance, and open-source tools including Prism (mock server), Spectral (JSON/YAML linter), and Elements (documentation components). Acquired by SmartBear in 2023, Stoplight is now positioned within SmartBear's API Hub solution group alongside SwaggerHub, with Spectral, Prism, and Elements progressively integrated into the unified API Hub experience. The platform supports OpenAPI v3.1, v3.0, v2.0, Arazzo v1.0, and AsyncAPI v2.x, with integrations for GitHub, GitLab, Bitbucket, and Azure DevOps. The Stoplight status page now redirects to stoplight.status.smartbear.com, confirming the operational consolidation under SmartBear.
finops:
- has_sources: true
  method: derived
  name: Stoplight Finops
  primary_unit: workspace (billed annually)
  service_category: ''
  slug: stoplight-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stoplight.png
json_schemas:
- name: Spectral Ruleset
  property_count: 5
  slug: stoplight-spectral-ruleset
json_structures:
- name: Stoplight Spectral Ruleset Structure
  property_count: 0
  slug: stoplight-spectral-ruleset-structure
jsonld:
- class_count: 6
  name: Stoplight Context
  property_count: 7
  slug: stoplight-context
layout: provider
modified: '2026-09-16'
name: Stoplight
nav: Providers
network: true
overview: 'Stoplight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Versions API, and 6 more. Tagged areas include API Design, API Documentation, API Governance, AsyncAPI, and Design-First.


  The Stoplight catalog on APIs.io includes 1 JSON-LD context and 5 Spectral governance rulesets.


  Stoplight''s developer surface includes developer portal, documentation, pricing, engineering blog, support, signup flow, getting-started guide, and 67 more developer resources.'
plans:
- name: Stoplight Plans Pricing
  plan_count: 8
  slug: stoplight-plans-pricing
- name: Stoplight Price Estimates
  plan_count: 0
  slug: stoplight-price-estimates
random_paper: 30
rate_limits:
- limit_count: 0
  name: Stoplight Rate Limits
  slug: stoplight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stoplight — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: stoplight-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Stoplight API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: stoplight-rules
- authorship: provider
  effective_rule_count: 47
  extends: []
  name: Stoplight — spectral action rules
  rule_count: 47
  severity_counts:
    error: 14
    hint: 0
    info: 0
    'off': 1
    warn: 32
  slug: stoplight-spectral-action-spectral-rules
- authorship: provider
  effective_rule_count: 42
  extends:
  - spectral:oas
  name: Stoplight — studiolab rules
  rule_count: 1
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 1
  slug: stoplight-studiolab-spectral-rules
- authorship: provider
  effective_rule_count: 18
  extends: []
  name: Stoplight — style guides rulebook series rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 0
    info: 0
    'off': 2
    warn: 6
  slug: stoplight-style-guides-rulebook-series-spectral-rules
score:
  band: exemplar
  composite: 75.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: base
      contribution: -0.77
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 72.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.55
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.5
    catalog_earned_first_party: 30.0
    catalog_gap: 37.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 86.4
    contract_quality: 60.6
    developer_ergonomics: 80.8
    discoverability: 66.1
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 75.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/stoplight/stoplight-2026-06-20T194601.png
security:
- kind: authentication
  name: Stoplight Authentication
  slug: stoplight-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Stoplight Domain Security
  slug: stoplight-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Stoplight Vulnerability Disclosure
  slug: stoplight-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Stoplight Trust Center
  slug: stoplight-trust-center
  summary_line: SOC 2, ISO/IEC 27001, NIST CSF
skill_count: 2
skills:
- name: stoplight-export-api-description
  slug: stoplight-export-api-description
  url: https://artifacts.apis.io/stoplight/skills/stoplight-export-api-description.md
- name: stoplight-publish-api-docs
  slug: stoplight-publish-api-docs
  url: https://artifacts.apis.io/stoplight/skills/stoplight-publish-api-docs.md
slug: stoplight
tags:
- API Design
- API Documentation
- API Governance
- AsyncAPI
- Design-First
- Developer Tools
- Linting
- Mock Servers
- OpenAPI
- SmartBear API Hub
- Style Guides
- Documentation
website: https://stoplight.io/
---
