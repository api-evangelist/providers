---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 3
  name: Tabfleet Agentic Access
  operation_count: 12
  slug: tabfleet-com-agentic-access
  summary_line: 12 operations · 7 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tabfleet.com
  baseurl_source: declared
  description: The Health API from Tabfleet — 1 operation(s) for health.
  name: Tabfleet Health API
  slug: tabfleet-com-health-api
- baseURL: https://api.tabfleet.com
  baseurl_source: declared
  description: The Sessions API from Tabfleet — 5 operation(s) for sessions.
  name: Tabfleet Sessions API
  slug: tabfleet-com-sessions-api
- baseURL: https://api.tabfleet.com
  baseurl_source: declared
  description: The Usage API from Tabfleet — 1 operation(s) for usage.
  name: Tabfleet Usage API
  slug: tabfleet-com-usage-api
- baseURL: https://api.tabfleet.com
  baseurl_source: declared
  description: The Viewer Settings API from Tabfleet — 1 operation(s) for viewer settings.
  name: Tabfleet Viewer Settings API
  slug: tabfleet-com-viewer-settings-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/tabfleet-com/agentic-access/tabfleet-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tabfleet-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tabfleet-com/rate-limits/tabfleet-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tabfleet-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tabfleet-com/plans/tabfleet-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tabfleet-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tabfleet-com/rules/tabfleet-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tabfleet-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tabfleet-com/json-ld/tabfleet-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tabfleet-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tabfleet-com/vocabulary/tabfleet-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tabfleet-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tabfleet-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tabfleet-com/data-model/tabfleet-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tabfleet-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/tabfleet-com/cli/tabfleet-com-cli.yml
  title: ''
  type: CLI
  url: cli/tabfleet-com-cli.yml
- group: design
  href: https://artifacts.apis.io/tabfleet-com/conventions/tabfleet-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tabfleet-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tabfleet-com/conventions/tabfleet-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tabfleet-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tabfleet-com/authentication/tabfleet-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tabfleet-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://tabfleet.com/docs/versioning
- group: design
  href: https://artifacts.apis.io/tabfleet-com/lifecycle/tabfleet-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tabfleet-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tabfleet-com/errors/tabfleet-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tabfleet-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tabfleet-com/conformance/tabfleet-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tabfleet-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tabfleet-com/llms/tabfleet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tabfleet-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tabfleet-com/well-known/tabfleet-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tabfleet-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tabfleet-com/hosts/tabfleet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tabfleet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tabfleet-com/vendors/tabfleet-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tabfleet-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tabfleet-com/packages/tabfleet-com-packages.yml
  title: ''
  type: Packages
  url: packages/tabfleet-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tabfleet.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@tabfleet/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tabfleet.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tabfleet.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://tabfleet.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://tabfleet.com/docs/mcp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tabfleet.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://tabfleet.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/tabfleet-com/security/tabfleet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabfleet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tabfleet.com/
created: '2026-11-26'
description: Tabfleet provides cloud browser infrastructure for AI agents, enabling developers to launch, navigate, and inspect real browsers in the cloud via MCP, REST API, or Chrome DevTools Protocol. Operated by Dalton Solutions, LLC in Burleson, Texas, Tabfleet offers temporary browser sessions with live viewing, API keys, and integration tools for building agent-driven web automation.
image: https://tabfleet.com/og.png
json_schemas:
- name: Budget
  property_count: 5
  slug: tabfleet-com-budget
- name: LiveView
  property_count: 6
  slug: tabfleet-com-live-view
- name: SessionConnection
  property_count: 10
  slug: tabfleet-com-session-connection
- name: Session
  property_count: 8
  slug: tabfleet-com-session
- name: ViewerPolicy
  property_count: 2
  slug: tabfleet-com-viewer-policy
jsonld:
- class_count: 5
  name: Tabfleet Com Context
  property_count: 21
  slug: tabfleet-com-context
layout: provider
modified: '2026-11-26'
name: Tabfleet
nav: Providers
network: true
overview: 'Tabfleet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, Sessions API, Usage API, and 1 more. Tagged areas include Cloud, Browser, Artificial Intelligence, Automation, and MCP.


  The Tabfleet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tabfleet''s developer surface includes CLI, authentication, pricing, documentation, getting-started guide, API reference, and 25 more developer resources.'
plans:
- name: Tabfleet Plans Pricing
  plan_count: 2
  slug: tabfleet-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Tabfleet Rate Limits
  slug: tabfleet-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Tabfleet API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 4
  slug: tabfleet-com-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 62.2
    discoverability: 83.9
    operational_transparency: 26.2
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Tabfleet Authentication
  slug: tabfleet-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tabfleet Domain Security
  slug: tabfleet-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: tabfleet-com-launch-browser-session
  slug: tabfleet-com-launch-browser-session
  url: https://artifacts.apis.io/tabfleet-com/skills/tabfleet-com-launch-browser-session.md
- name: tabfleet-com-launch-browser
  slug: tabfleet-com-launch-browser
  url: https://artifacts.apis.io/tabfleet-com/skills/tabfleet-com-launch-browser.md
slug: tabfleet-com
tags:
- Cloud
- Browser
- Artificial Intelligence
- Automation
- MCP
website: https://tabfleet.com/
---
