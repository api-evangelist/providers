---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 109
  human_in_the_loop: 1
  name: MeroFoundry Agentic Access
  operation_count: 184
  slug: merofoundry-com-agentic-access
  summary_line: 184 operations · 109 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.merofoundry.app
  baseurl_source: declared
  description: The forms API from MeroFoundry — 2 operation(s) for forms.
  name: MeroFoundry Forms API
  slug: merofoundry-com-forms-api
- baseURL: https://api.merofoundry.app
  baseurl_source: declared
  description: The pages API from MeroFoundry — 3 operation(s) for pages.
  name: MeroFoundry Pages API
  slug: merofoundry-com-pages-api
- baseURL: https://api.merofoundry.app
  baseurl_source: declared
  description: The public API from MeroFoundry — 110 operation(s) for public.
  name: MeroFoundry Public API
  slug: merofoundry-com-public-api
- baseURL: https://api.merofoundry.app
  baseurl_source: declared
  description: The push devices API from MeroFoundry — 2 operation(s) for push devices.
  name: MeroFoundry push devices API
  slug: merofoundry-com-push-devices-api
- baseURL: https://api.merofoundry.app
  baseurl_source: declared
  description: The records API from MeroFoundry — 4 operation(s) for records.
  name: MeroFoundry Records API
  slug: merofoundry-com-records-api
- baseURL: https://api.merofoundry.app
  baseurl_source: declared
  description: The stats API from MeroFoundry — 1 operation(s) for stats.
  name: MeroFoundry Stats API
  slug: merofoundry-com-stats-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/merofoundry-com/capabilities/merofoundry-com-capability-edges.yml
  title: MeroFoundry Business Capability Map
  type: CapabilityMap
  url: capabilities/merofoundry-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/merofoundry-com/agentic-access/merofoundry-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/merofoundry-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/merofoundry-com/plans/merofoundry-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/merofoundry-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/merofoundry-com/rules/merofoundry-com-rules.yml
  title: ''
  type: Spectral
  url: rules/merofoundry-com-rules.yml
- group: design
  href: https://artifacts.apis.io/merofoundry-com/json-ld/merofoundry-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/merofoundry-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/merofoundry-com/vocabulary/merofoundry-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/merofoundry-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/merofoundry-com/data-model/merofoundry-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/merofoundry-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/merofoundry-com/conventions/merofoundry-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/merofoundry-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/merofoundry-com/conventions/merofoundry-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/merofoundry-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/merofoundry-com/authentication/merofoundry-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/merofoundry-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/merofoundry-com/errors/merofoundry-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/merofoundry-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/merofoundry-com/conformance/merofoundry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merofoundry-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/merofoundry-com/llms/merofoundry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merofoundry-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/merofoundry-com/mcp/merofoundry-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/merofoundry-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/merofoundry-com/well-known/merofoundry-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/merofoundry-com-security.txt
- group: auth
  href: https://artifacts.apis.io/merofoundry-com/well-known/merofoundry-com-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/merofoundry-com-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/merofoundry-com/well-known/merofoundry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/merofoundry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/merofoundry-com/hosts/merofoundry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/merofoundry-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://merofoundry.com/security
- group: start
  title: ''
  type: Login
  url: https://platform.merofoundry.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.merofoundry.app/guide
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.merofoundry.app
- group: auth
  href: https://artifacts.apis.io/merofoundry-com/security/merofoundry-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/merofoundry-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/merofoundry-com/security/merofoundry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merofoundry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merofoundry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.merofoundry.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://merofoundry.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://merofoundry.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://merofoundry.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://merofoundry.com/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.merofoundry.app/openapi.json
  - status: 401
    url: https://platform.merofoundry.com/mcp
  - status: 200
    url: https://merofoundry.com/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MeroFoundry is an AI application platform developed by MERO Consulting Inc., a Pennsylvania corporation. It enables users to build data models, business rules, and user interfaces in a single platform, leveraging AI coding agents or a browser-based builder. The platform emphasizes data privacy, versioning, and collaborative workflows, offering features such as sign‑in integration, rule execution, change logging, and secure data handling. MeroFoundry aims to streamline app development and deployment for teams and enterprises.
image: https://merofoundry.com/og-image.png
json_schemas:
- name: ApplicationResponse
  property_count: 25
  slug: merofoundry-com-application-response
- name: DomainResponse
  property_count: 18
  slug: merofoundry-com-domain-response
- name: ModelDetailResponse
  property_count: 18
  slug: merofoundry-com-model-detail-response
- name: RuleResponse
  property_count: 19
  slug: merofoundry-com-rule-response
- name: SiteReleaseResponse
  property_count: 16
  slug: merofoundry-com-site-release-response
- name: UpdateApplicationRequest
  property_count: 22
  slug: merofoundry-com-update-application-request
jsonld:
- class_count: 120
  name: Merofoundry Com Context
  property_count: 256
  slug: merofoundry-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at platform.merofoundry.com.
  name: MeroFoundry MCP Server
  slug: merofoundry-com-mcp-yml
modified: '2026-11-18'
name: MeroFoundry
nav: Providers
network: true
overview: 'MeroFoundry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Forms API, Pages API, Public API, and 3 more. Tagged areas include Artificial Intelligence, Platform, Application Development, Low-Code, and Privacy.


  The MeroFoundry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MeroFoundry''s developer surface includes authentication, getting-started guide, documentation, pricing, support, and 25 more developer resources.'
plans:
- name: MeroFoundry Plans Pricing
  plan_count: 5
  slug: merofoundry-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: MeroFoundry API Rules
  rule_count: 42
  severity_counts:
    error: 27
    hint: 0
    info: 2
    warn: 13
  slug: merofoundry-com-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.78
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/merofoundry-com/merofoundry-com-2026-12-08T230824.png
security:
- kind: authentication
  name: MeroFoundry Authentication
  slug: merofoundry-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MeroFoundry Domain Security
  slug: merofoundry-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MeroFoundry Vulnerability Disclosure
  slug: merofoundry-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: merofoundry-com
tags:
- Artificial Intelligence
- Platform
- Application Development
- Low-Code
- Privacy
website: https://merofoundry.com/
---
