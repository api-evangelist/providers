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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 2
  name: Dev Proxy Agentic Access
  operation_count: 6
  slug: dev-proxy-agentic-access
  summary_line: 6 operations · 4 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Dev Proxy is a Microsoft command-line tool for simulating, testing, and debugging API interactions during development.
  name: Dev Proxy
  slug: dev-proxy
- baseURL: http://localhost:8897
  baseurl_source: spec
  description: The JWT API from Dev Proxy — 1 operation(s) for jwt.
  name: Dev Proxy JWT API
  slug: dev-proxy-jwt-api
- baseURL: http://localhost:8897
  baseurl_source: spec
  description: The Proxy API from Dev Proxy — 4 operation(s) for proxy.
  name: Dev Proxy API
  slug: dev-proxy-proxy-api
artifact_total: 26
collections:
- collection_type: open
  name: Microsoft Dev Proxy — Proxy JWT API
  slug: open-dev-proxy-jwt-api
- collection_type: open
  name: Microsoft Dev — JWT Proxy API
  slug: open-dev-proxy-proxy-api
- collection_type: open
  name: Microsoft Dev Proxy — Proxy API
  slug: open-dev-proxy
common:
- group: auth
  href: https://artifacts.apis.io/dev-proxy/well-known/dev-proxy-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dev-proxy-www-security.txt
- group: agent
  href: https://artifacts.apis.io/dev-proxy/well-known/dev-proxy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dev-proxy-well-known.yml
- group: design
  href: https://artifacts.apis.io/dev-proxy/rules/dev-proxy-rules.yml
  title: ''
  type: Spectral
  url: rules/dev-proxy-rules.yml
- group: design
  href: https://artifacts.apis.io/dev-proxy/json-ld/dev-proxy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dev-proxy-context.jsonld
- group: design
  href: https://artifacts.apis.io/dev-proxy/vocabulary/dev-proxy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dev-proxy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dev-proxy/data-model/dev-proxy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dev-proxy-data-model.yml
- group: build
  href: https://artifacts.apis.io/dev-proxy/cli/dev-proxy-cli.yml
  title: ''
  type: CLI
  url: cli/dev-proxy-cli.yml
- group: design
  href: https://artifacts.apis.io/dev-proxy/errors/dev-proxy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dev-proxy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dev-proxy/conformance/dev-proxy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dev-proxy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dev-proxy/llms/dev-proxy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dev-proxy-llms.txt
- group: other
  href: https://artifacts.apis.io/dev-proxy/hosts/dev-proxy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dev-proxy-hosts.yml
- group: other
  href: https://artifacts.apis.io/dev-proxy/vendors/dev-proxy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dev-proxy-vendors.yml
- group: build
  href: https://artifacts.apis.io/dev-proxy/packages/dev-proxy-packages.yml
  title: ''
  type: SDKs
  url: packages/dev-proxy-packages.yml
- group: build
  href: https://artifacts.apis.io/dev-proxy/packages/dev-proxy-packages.yml
  title: ''
  type: Packages
  url: packages/dev-proxy-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.microsoft.com/privacy?icid=DSM_Footer_Company_Privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/mcpp/blog/marketplace-blog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/dev-proxy/plans/dev-proxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dev-proxy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dev-proxy/rate-limits/dev-proxy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dev-proxy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dev-proxy/finops/dev-proxy-finops.yml
  title: ''
  type: FinOps
  url: finops/dev-proxy-finops.yml
- group: agent
  href: https://artifacts.apis.io/dev-proxy/agentic-access/dev-proxy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dev-proxy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dev-proxy/security/dev-proxy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dev-proxy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dev-proxy/security/dev-proxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dev-proxy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://learn.microsoft.com/en-us/microsoft-cloud/dev/dev-proxy/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft/dev-proxy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/win-dev-skills
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/dotnet/dev-proxy
created: '2026-03-27'
description: 'Dev Proxy is an open-source Microsoft command-line API simulator that intercepts HTTP requests so developers can test apps beyond the happy path: simulating errors, throttling, rate limits, latency and mocked responses, with a local control-plane API on localhost:8897 and an official MCP server (@devproxy/mcp) for AI assistants.'
finops:
- has_sources: false
  method: generated
  name: Dev Proxy Finops
  primary_unit: request
  service_category: API
  slug: dev-proxy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dev-proxy.png
json_schemas:
- name: JwtInfo
  property_count: 1
  slug: dev-proxy-jwt-info
- name: JwtOptions
  property_count: 8
  slug: dev-proxy-jwt-options
- name: ProxyInfo
  property_count: 2
  slug: dev-proxy-proxy-info
jsonld:
- class_count: 3
  name: Dev Proxy Context
  property_count: 11
  slug: dev-proxy-context
layout: provider
modified: '2026-11-12'
name: Dev Proxy
nav: Providers
network: true
overview: 'Dev Proxy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including JWT API, and 2 more. Tagged areas include Debugging Proxy, Proxy, API Simulation, Testing, and CLI.


  The Dev Proxy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dev Proxy''s developer surface includes CLI, support, changelog, engineering blog, getting-started guide, and 26 more developer resources.'
plans:
- name: Dev Proxy Plans Pricing
  plan_count: 3
  slug: dev-proxy-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Dev Proxy Rate Limits
  slug: dev-proxy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Dev Proxy API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: dev-proxy-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.64
  coverage:
    artifact_dirs: 28
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 53.9
    developer_ergonomics: 59.8
    discoverability: 73.3
    operational_transparency: 35.7
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dev-proxy/dev-proxy-2026-06-20T175945.png
security:
- kind: domain-security
  name: Dev Proxy Domain Security
  slug: dev-proxy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dev Proxy Vulnerability Disclosure
  slug: dev-proxy-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 9
skills:
- name: pr-review
  slug: pr-review
- name: winui-code-review
  slug: winui-code-review
- name: winui-design
  slug: winui-design
- name: winui-dev-workflow
  slug: winui-dev-workflow
- name: winui-packaging
  slug: winui-packaging
- name: winui-session-report
  slug: winui-session-report
- name: winui-setup
  slug: winui-setup
- name: winui-ui-testing
  slug: winui-ui-testing
- name: winui-wpf-migration
  slug: winui-wpf-migration
slug: dev-proxy
tags:
- Debugging Proxy
- Proxy
- API Simulation
- Testing
- CLI
- Microsoft
- Open Source
- MCP
website: https://learn.microsoft.com/en-us/microsoft-cloud/dev/dev-proxy/overview
---
