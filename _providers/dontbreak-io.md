---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 26.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.dontbreak.io/api
  baseurl_source: declared
  description: REST API for starting a group (suite) of DontBreak checks from a deploy pipeline and polling the run result until it passes, fails or is cancelled. Authenticated with a Bearer API key plus a secret ma
  name: DontBreak CI/CD API
  slug: dontbreak-ci-cd-api
- description: Free public remote MCP server (Streamable HTTP, no sign-in, no API key) that lets AI assistants run DontBreak's checkout checker, ad landing page checker and sign-up checker against a website and fetc
  name: DontBreak MCP Server
  slug: dontbreak-mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/dontbreak-io/rate-limits/dontbreak-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dontbreak-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dontbreak-io/plans/dontbreak-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dontbreak-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dontbreak-io/rules/dontbreak-io-rules.yml
  title: ''
  type: Spectral
  url: rules/dontbreak-io-rules.yml
- group: design
  href: https://artifacts.apis.io/dontbreak-io/json-ld/dontbreak-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dontbreak-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/dontbreak-io/vocabulary/dontbreak-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dontbreak-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dontbreak-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dontbreak-io/data-model/dontbreak-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dontbreak-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/dontbreak-io/conventions/dontbreak-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dontbreak-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dontbreak-io/authentication/dontbreak-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dontbreak-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/dontbreak-io/lifecycle/dontbreak-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dontbreak-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dontbreak-io/lifecycle/dontbreak-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dontbreak-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dontbreak-io/errors/dontbreak-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dontbreak-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dontbreak-io/conformance/dontbreak-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dontbreak-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dontbreak-io/llms/dontbreak-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dontbreak-io-llms.txt
- group: build
  href: https://artifacts.apis.io/dontbreak-io/mcp/dontbreak-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dontbreak-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dontbreak-io/mcp/dontbreak-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dontbreak-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dontbreak-io/well-known/dontbreak-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dontbreak-io-security.txt
- group: agent
  href: https://artifacts.apis.io/dontbreak-io/well-known/dontbreak-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dontbreak-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dontbreak-io/hosts/dontbreak-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dontbreak-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dontbreak-io/integrations/dontbreak-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dontbreak-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dontbreak-io/vendors/dontbreak-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dontbreak-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dontbreak-io/packages/dontbreak-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dontbreak-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dontbreak-io/packages/dontbreak-io-packages.yml
  title: ''
  type: Packages
  url: packages/dontbreak-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/dontbreak-io/security/dontbreak-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dontbreak-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dontbreak-io/security/dontbreak-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dontbreak-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dontbreak-io/security/dontbreak-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dontbreak-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dontbreak.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dontbreak.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dontbreak.io/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dontbreak.io/ci-cd-integration/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dontbreak.io/quick-start/
- group: operate
  title: ''
  type: Support
  url: https://dontbreak.io/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dontbreakio
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dontbreakio/action
- group: commercial
  title: ''
  type: Pricing
  url: https://dontbreak.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.dontbreak.io/register
- group: start
  title: ''
  type: Login
  url: https://app.dontbreak.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.dontbreak.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.dontbreak.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dontbreak.io
- group: auth
  title: ''
  type: Security
  url: https://dontbreak.io/security/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dontbreakio
- group: other
  title: ''
  type: X
  url: https://x.com/dontbreakio
- group: other
  title: ''
  type: Subprocessors
  url: https://app.dontbreak.io/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://app.dontbreak.io/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.dontbreak.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://dontbreak.io/security/
created: '2026-12-24'
description: DontBreak (operated by Audiencely UAB) is an AI-powered, no-code user journey monitoring platform for online stores, SaaS businesses and digital agencies. It walks checkout, signup, login and booking flows in real Chrome and Firefox browsers at desktop and mobile sizes, on a schedule or after each deploy, and alerts the team by Slack or email with the step that broke, a screenshot and a video. Developers start groups of checks from any CI pipeline through a small REST API (or the dontbreakio/action GitHub Action), and AI assistants reach its free checkout checker through a public remote MCP server at app.dontbreak.io/mcp.
image: https://dontbreak.io/og.png?v=4
json_schemas:
- name: GetApiResultsRunRunidResponse
  property_count: 2
  slug: dontbreak-io-get-api-results-run-runid-response
- name: PostApiLaunchSuiteSuiteuuidRequest
  property_count: 1
  slug: dontbreak-io-post-api-launch-suite-suiteuuid-request
- name: PostApiLaunchSuiteSuiteuuidResponse
  property_count: 11
  slug: dontbreak-io-post-api-launch-suite-suiteuuid-response
jsonld:
- class_count: 4
  name: Dontbreak Io Context
  property_count: 4
  slug: dontbreak-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.dontbreak.io over streamable HTTP; 4 tools listed.
  name: DontBreak
  slug: dontbreak
modified: '2026-12-25'
name: DontBreak
nav: Providers
network: true
overview: 'DontBreak is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including CI/CD API, and 1 more. Tagged areas include Company, Synthetic Monitoring, Checkout Monitoring, End-to-End Testing, and E-Commerce.


  The DontBreak catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DontBreak''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 40 more developer resources.'
plans:
- name: DontBreak Plans Pricing
  plan_count: 7
  slug: dontbreak-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: DontBreak Rate Limits
  slug: dontbreak-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: DontBreak API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: dontbreak-io-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 19.5
      score: 45.1
      weight: 0.15
    base: 53.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.01
  coverage:
    artifact_dirs: 24
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 45.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DontBreak Authentication
  slug: dontbreak-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DontBreak Domain Security
  slug: dontbreak-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: DontBreak Vulnerability Disclosure
  slug: dontbreak-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: DontBreak Trust Center
  slug: dontbreak-io-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: gate-deploy-on-checks
  slug: dontbreak-io-gate-deploy-on-checks
  url: https://artifacts.apis.io/dontbreak-io/skills/dontbreak-io-gate-deploy-on-checks.md
slug: dontbreak-io
tags:
- Company
- Synthetic Monitoring
- Checkout Monitoring
- End-to-End Testing
- E-Commerce
- Shopify
- WooCommerce
- CI/CD
- MCP
- No-Code Testing
website: https://dontbreak.io/
---
