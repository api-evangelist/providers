---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Inbound REST endpoints into the Nextworld Platform. Every table and logic block created in the platform automatically exposes a set of endpoints for fetching, inserting, updating and deleting records '
  name: Nextworld Platform REST API
  slug: nextworld-platform-rest-api
- description: 'Remote Model Context Protocol server operated by Nextworld at apps.nextworld.net/ai/mcp. An MCP client connects to a single application, project or metadata bundle via a per-user URL generated inside '
  name: Nextworld MCP Server
  slug: nextworld-mcp-server
artifact_total: 12
asyncapis:
- description: ''
  name: Nextworld Events Webhooks
  slug: nextworld-events-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/nextworld/security/nextworld-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nextworld-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nextworld/security/nextworld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextworld-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextw.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nextw.com/platform/developer-studio
- group: docs
  title: ''
  type: Documentation
  url: https://www.nextw.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.nextw.com/docs/developerstudiointeroperability
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nextw.com/docs/developerstudioquickstart
- group: operate
  title: ''
  type: Support
  url: https://community.nextw.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nextw.com/tech-blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nextw.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.nextworld.net/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nextw.com/utility/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nextw.com/utility/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.nextw.com/utility/compliance
- group: agent
  href: https://artifacts.apis.io/nextworld/llms/nextworld-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextworld-llms.txt
- group: agent
  href: https://artifacts.apis.io/nextworld/mcp/nextworld-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nextworld-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nextworld/well-known/nextworld-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nextworld-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nextworld/scopes/nextworld-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nextworld-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nextworld/authentication/nextworld-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nextworld-authentication.yml
- group: design
  href: https://artifacts.apis.io/nextworld/conventions/nextworld-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nextworld-conventions.yml
- group: design
  href: https://artifacts.apis.io/nextworld/lifecycle/nextworld-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nextworld-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nextworld/lifecycle/nextworld-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nextworld-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nextworld/conformance/nextworld-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nextworld-conformance.yml
- group: design
  href: https://artifacts.apis.io/nextworld/asyncapi/nextworld-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nextworld-events-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/nextworld/plans/nextworld-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nextworld-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nextworld/rate-limits/nextworld-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nextworld-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/nextworld/sandbox/nextworld-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nextworld-sandbox.yml
- group: build
  href: https://artifacts.apis.io/nextworld/packages/nextworld-packages.yml
  title: ''
  type: Packages
  url: packages/nextworld-packages.yml
- group: commercial
  href: https://artifacts.apis.io/nextworld/terms/nextworld-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nextworld-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nextworld/privacy/nextworld-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nextworld-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nextworld/compliance/nextworld-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nextworld-compliance.yml
- group: other
  href: https://artifacts.apis.io/nextworld/eligibility/nextworld-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nextworld-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nextworld/data-license/nextworld-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nextworld-data-license.yml
created: '2026-08-26'
description: Nextworld is a Denver, Colorado enterprise application platform company founded by members of the original JD Edwards team. Its AI-native, no-code platform lets enterprises build, extend and govern mission-critical applications on top of existing ERP investments — the company markets this as eliminating "Shadow ERP", the layer of spreadsheets and side systems that accumulates when an ERP cannot keep up. The platform surfaces to developers and agents through Developer Studio, Logic Builder, workflow automation, REST-based inbound and outbound endpoints, event emissions to AWS EventBridge, inbound webhooks, and a remote Model Context Protocol (MCP) server at apps.nextworld.net that exposes per-application record and workflow operations to MCP clients such as Claude and ChatGPT. Nextworld reports 600+ enterprise customers across distribution, manufacturing, engineering and construction, telecommunications, utilities, and food and beverage.
finops:
- has_sources: true
  method: derived
  name: Nextworld Finops
  primary_unit: subscription
  service_category: ''
  slug: nextworld-finops
  template: false
image: https://cdn.prod.website-files.com/68fbb4299bc0c9e658c018cc/6978e9a290aa1dc1c6a606c3_Nextworld_OpenGraph.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at apps.nextworld.net requiring OAuth.
  name: Nextworld MCP Server
  slug: nextworld-mcp-server
modified: '2026-08-26'
name: Nextworld
nav: Providers
network: true
overview: 'Nextworld is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, No-Code, Enterprise Application Platform, and Workflow Automation.


  The Nextworld catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Nextworld''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Nextworld Plans Pricing
  plan_count: 2
  slug: nextworld-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Nextworld Rate Limits
  slug: nextworld-rate-limits
scopes:
- name: Nextworld Scopes
  scope_count: 5
  slug: nextworld-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 49.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.19
  coverage:
    artifact_dirs: 27
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 52.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nextworld/nextworld-2026-09-02T150753.png
security:
- kind: authentication
  name: Nextworld Authentication
  slug: nextworld-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Nextworld Domain Security
  slug: nextworld-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nextworld Vulnerability Disclosure
  slug: nextworld-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Nextworld Trust Center
  slug: nextworld-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISAE 3000, ISAE 3402, CSA STAR Level 1
slug: nextworld
tags:
- Company
- ERP
- No-Code
- Enterprise Application Platform
- Workflow Automation
- Artificial Intelligence
- MCP
- Integration
- Manufacturing
- Distribution
website: https://www.nextw.com/
---
