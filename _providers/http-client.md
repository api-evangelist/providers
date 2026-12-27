---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: JetBrains HTTP Client lets developers compose, edit, and execute HTTP, gRPC, WebSocket, and GraphQL requests directly within IntelliJ-based IDEs using .http and .rest files, with environment variables
  name: HTTP Client
  slug: http-client
- baseURL: https://resources.jetbrains.com
  baseurl_source: declared
  description: JetBrains HTTP Client API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: JetBrains HTTP Client API
  slug: http-client-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/http-client/rules/http-client-rules.yml
  title: ''
  type: Spectral
  url: rules/http-client-rules.yml
- group: design
  href: https://artifacts.apis.io/http-client/json-ld/http-client-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/http-client-context.jsonld
- group: design
  href: https://artifacts.apis.io/http-client/vocabulary/http-client-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/http-client-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/http-client/data-model/http-client-data-model.yml
  title: ''
  type: DataModel
  url: data-model/http-client-data-model.yml
- group: design
  href: https://artifacts.apis.io/http-client/conformance/http-client-conformance.yml
  title: ''
  type: Conformance
  url: conformance/http-client-conformance.yml
- group: auth
  href: https://artifacts.apis.io/http-client/well-known/http-client-jetbrains-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/http-client-jetbrains-security.txt
- group: agent
  href: https://artifacts.apis.io/http-client/llms/http-client-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/http-client-llms.txt
- group: auth
  href: https://artifacts.apis.io/http-client/well-known/http-client-youtrack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/http-client-youtrack-security.txt
- group: auth
  href: https://artifacts.apis.io/http-client/well-known/http-client-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/http-client-security.txt
- group: agent
  href: https://artifacts.apis.io/http-client/well-known/http-client-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/http-client-well-known.yml
- group: other
  href: https://artifacts.apis.io/http-client/hosts/http-client-hosts.yml
  title: ''
  type: Hosts
  url: hosts/http-client-hosts.yml
- group: build
  href: https://artifacts.apis.io/http-client/integrations/http-client-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/http-client-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/http-client/vendors/http-client-vendors.yml
  title: ''
  type: Vendors
  url: vendors/http-client-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.jetbrains.com/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jetbrains.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.jetbrains.com/teamcity/signup/cloud-enterprise/
- group: auth
  title: ''
  type: Security
  url: https://blog.jetbrains.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jetbrains.com/privacy-security/
- group: build
  title: ''
  type: Postman
  url: https://learning.postman.com/docs/getting-started/importing-and-exporting/exporting-data/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jetbrains.com/youtrack/features/onboarding_pack.html
- group: commercial
  href: https://artifacts.apis.io/http-client/plans/http-client-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/http-client-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/http-client/rate-limits/http-client-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/http-client-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/http-client/finops/http-client-finops.yml
  title: ''
  type: FinOps
  url: finops/http-client-finops.yml
- group: auth
  href: https://artifacts.apis.io/http-client/security/http-client-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/http-client-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/http-client/security/http-client-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/http-client-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jetbrains.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.jetbrains.com/help/idea/http-client-in-product-code-editor.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JetBrains
- group: other
  title: ''
  type: Company
  url: https://www.jetbrains.com
- group: company
  title: ''
  type: Blog
  url: https://blog.jetbrains.com/idea/feed/
coverage:
  checked: '2026-12-09'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.jetbrains.com/help/idea/http-client-in-product-code-editor.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-27'
description: HTTP Client is JetBrains' built-in tool for creating, editing, and executing HTTP requests directly from the IDE. Requests are stored in .http and .rest files alongside source code, with code highlighting, completion for hosts and methods, code folding, inline documentation, and live templates accelerating composition. The client supports HTTP/1.1 and HTTP/2 requests, gRPC unary and server-streaming calls, WebSocket connections, GraphQL operations, server-sent events, and imports from cURL and Postman collections. Environment files define reusable variables across global, request, and secured scopes; the cookie jar, request history, run/debug configurations, and Services tool window response viewer round out a workflow tightly integrated with the IntelliJ-based IDE family.
finops:
- has_sources: false
  method: generated
  name: JetBrains HTTP Client Finops
  primary_unit: request
  service_category: API
  slug: http-client-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/http-client.png
json_schemas:
- name: PostApiUploadRequest
  property_count: 2
  slug: http-client-post-api-upload-request
jsonld:
- class_count: 1
  name: Http Client Context
  property_count: 2
  slug: http-client-context
layout: provider
modified: '2026-04-28'
name: JetBrains HTTP Client
nav: Providers
network: true
overview: 'JetBrains HTTP Client is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Testing, Clients, Developer Tools, HTTP Client, and IDE Extension.


  The JetBrains HTTP Client catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JetBrains HTTP Client''s developer surface includes support, signup flow, getting-started guide, documentation, engineering blog, and 25 more developer resources.'
plans:
- name: JetBrains HTTP Client Plans Pricing
  plan_count: 3
  slug: http-client-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: JetBrains HTTP Client Rate Limits
  slug: http-client-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: JetBrains HTTP Client API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 2
  slug: http-client-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 33.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.82
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 19.9
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 34.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
screenshot: https://apis.io/screenshots/http-client/http-client-2026-06-20T182910.png
security:
- kind: domain-security
  name: JetBrains HTTP Client Domain Security
  slug: http-client-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JetBrains HTTP Client Vulnerability Disclosure
  slug: http-client-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: http-client
tags:
- API Testing
- Clients
- Developer Tools
- HTTP Client
- IDE Extension
- IntelliJ
- JetBrains
- REST Client
website: https://www.jetbrains.com
---
