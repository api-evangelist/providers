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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Automation Preflight API Agentic Access
  operation_count: 5
  slug: automation-preflight-api-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 2
apis:
- baseURL: https://preflight.tinyopsstudio.com
  baseurl_source: declared
  description: The Acceptance Pack API from Automation Preflight API — 1 operation(s) for acceptance pack.
  name: Automation Preflight API Acceptance Pack API
  phrasing_intents:
  - id: buildAutomationAcceptancePack
    intent: Build an automation acceptance pack
    question: Can I get an acceptance pack for a public page to test automation?
  phrasing_ops: 1
  slug: automation-preflight-api-acceptance-pack-api
- baseURL: https://preflight.tinyopsstudio.com
  baseurl_source: declared
  description: The Analyze API from Automation Preflight API — 1 operation(s) for analyze.
  name: Automation Preflight API Analyze API
  phrasing_intents:
  - id: analyzeIntegrationReadiness
    intent: Check a public page for automation readiness
    question: Is this public page ready to be automated?
  phrasing_ops: 1
  slug: automation-preflight-api-analyze-api
- baseURL: https://preflight.tinyopsstudio.com
  baseurl_source: declared
  description: The Direct API from Automation Preflight API — 1 operation(s) for direct.
  name: Automation Preflight API Direct API
  phrasing_intents:
  - id: analyzeIntegrationReadiness
    intent: Check a public page for automation readiness
    question: Is this public page ready to be automated?
  phrasing_ops: 1
  slug: automation-preflight-api-direct-api
- baseURL: https://preflight.tinyopsstudio.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Automation Preflight API — 1 operation(s) for health.
  name: Automation Preflight API Health API
  phrasing_intents:
  - id: health
    intent: Check service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: automation-preflight-api-health-api
artifact_total: 19
collections:
- collection_type: open
  name: TinyOps Automation Integration Preflight Acceptance Pack API
  slug: open-automation-preflight-api-acceptance-pack-api
- collection_type: open
  name: TinyOps Automation Integration Preflight Analyze API
  slug: open-automation-preflight-api-analyze-api
- collection_type: open
  name: TinyOps Automation Integration Preflight - Access Direct API
  slug: open-automation-preflight-api-direct-api
- collection_type: open
  name: Automation Preflight Health API
  slug: open-automation-preflight-api-health-api
common:
- group: design
  href: https://artifacts.apis.io/automation-preflight-api/rules/automation-preflight-api-rules.yml
  title: ''
  type: Spectral
  url: rules/automation-preflight-api-rules.yml
- group: other
  href: https://artifacts.apis.io/automation-preflight-api/hosts/automation-preflight-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/automation-preflight-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/automation-preflight-api/vendors/automation-preflight-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/automation-preflight-api-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.market/
- group: company
  title: ''
  type: Website
  url: https://tinyopsstudio.com/
- group: agent
  href: https://artifacts.apis.io/automation-preflight-api/mcp/automation-preflight-api-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/automation-preflight-api-mcp.yml
- group: other
  href: https://artifacts.apis.io/automation-preflight-api/overlays/automation-preflight-api-direct-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/automation-preflight-api-direct-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/automation-preflight-api/security/automation-preflight-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/automation-preflight-api-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/automation-preflight-api/agentic-access/automation-preflight-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/automation-preflight-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/automation-preflight-api/authentication/automation-preflight-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/automation-preflight-api-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tinyopsstudio.com/automation-preflight-api
- group: operate
  title: ''
  type: Support
  url: https://tinyopsstudio.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tinyopsstudio
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/tinyopsstudio/automation-preflight-api-demo
- group: commercial
  title: ''
  type: X-SourceLicense
  url: https://tinyopsstudio.com/automation-preflight-api-source-license
- group: commercial
  title: ''
  type: Pricing
  url: https://api.market/store/tinyopsstudio/automation-preflight
- group: start
  title: ''
  type: SignUp
  url: https://tinyopsstudio.gumroad.com/l/automation-preflight-api-500
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tinyopsstudio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tinyopsstudio.com/privacy
- group: other
  href: https://artifacts.apis.io/automation-preflight-api/a2a/automation-preflight-api-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/automation-preflight-api-a2a.yml
- group: agent
  href: https://artifacts.apis.io/automation-preflight-api/well-known/automation-preflight-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/automation-preflight-api-well-known.yml
- group: agent
  href: https://artifacts.apis.io/automation-preflight-api/llms/automation-preflight-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/automation-preflight-api-llms.txt
- group: agent
  title: ''
  type: LLMsTxt Source
  url: https://tinyopsstudio.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/automation-preflight-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/automation-preflight-api/conventions/automation-preflight-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/automation-preflight-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/automation-preflight-api/errors/automation-preflight-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/automation-preflight-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/automation-preflight-api/lifecycle/automation-preflight-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/automation-preflight-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/automation-preflight-api/conformance/automation-preflight-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/automation-preflight-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/automation-preflight-api/data-model/automation-preflight-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/automation-preflight-api-data-model.yml
- group: operate
  href: https://artifacts.apis.io/automation-preflight-api/rate-limits/automation-preflight-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/automation-preflight-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/automation-preflight-api/plans/automation-preflight-api-plans.yml
  title: ''
  type: Plans
  url: plans/automation-preflight-api-plans.yml
- group: start
  href: https://artifacts.apis.io/automation-preflight-api/sandbox/automation-preflight-api-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/automation-preflight-api-sandbox.yml
- group: build
  href: https://artifacts.apis.io/automation-preflight-api/examples/automation-preflight-api-analyze-example.json
  title: ''
  type: Examples
  url: examples/automation-preflight-api-analyze-example.json
- group: build
  href: https://artifacts.apis.io/automation-preflight-api/examples/automation-preflight-api-health-and-errors-example.json
  title: ''
  type: Examples
  url: examples/automation-preflight-api-health-and-errors-example.json
- group: commercial
  href: https://artifacts.apis.io/automation-preflight-api/terms/automation-preflight-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/automation-preflight-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/automation-preflight-api/eligibility/automation-preflight-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/automation-preflight-api-eligibility.yml
created: '2026-07-29'
description: 'A self-serve REST API by TinyOps Studio LLC that inspects a public URL and returns deterministic, bounded JSON integration-readiness evidence across reachability, integration surface, and readiness scoring. It rejects private/credential-bearing targets, honors robots exclusions, bounds redirects and response sizes, does not execute JavaScript, and does not return raw HTML. Three operations are published: an open POST /analyze that answers without a key, a metered POST /direct/analyze authenticated with a Gumroad license key, and POST /acceptance-pack which returns launch gates, acceptance tests, and a prioritized remediation backlog. Sold as a $19 pack of 500 analyses, as pay-as-you-go units on API.market, per-run on AgenticTrade, and as a separately licensed source bundle (the Cloudflare Workers implementation, a $2,500 one-time non-exclusive license for one organization).'
examples:
- key_count: 4
  name: Automation Preflight API Analyze Example
  slug: automation-preflight-api-analyze-example
- key_count: 2
  name: Automation Preflight API Health And Errors Example
  slug: automation-preflight-api-health-and-errors-example
finops:
- has_sources: true
  method: derived
  name: Automation Preflight API Finops
  primary_unit: request
  service_category: ''
  slug: automation-preflight-api-finops
  template: false
image: https://tinyopsstudio.com/assets/tinyops-logo-mark-v4.png
layout: provider
modified: '2026-08-09'
name: Automation Preflight API
nav: Providers
network: true
overview: 'Automation Preflight API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Acceptance Pack API, Analyze API, Direct API, and 1 more. Tagged areas include Automation, Integration, Developer Tools, Readiness, and Testing.


  The Automation Preflight API catalog on APIs.io includes 1 Spectral governance ruleset.


  Automation Preflight API''s developer surface includes documentation, authentication, support, pricing, signup flow, sandbox, code examples, and 29 more developer resources.'
plans:
- name: Automation Preflight API Plans
  plan_count: 4
  slug: automation-preflight-api-plans
random_paper: 18
rate_limits:
- limit_count: 2
  name: Automation Preflight API Rate Limits
  slug: automation-preflight-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Automation Preflight API API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: automation-preflight-api-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.16
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 56.9
    developer_ergonomics: 43.6
    discoverability: 80.4
    operational_transparency: 23.8
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/automation-preflight-api/automation-preflight-api-2026-08-17T080618.png
security:
- kind: authentication
  name: Automation Preflight API Authentication
  slug: automation-preflight-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Automation Preflight API Domain Security
  slug: automation-preflight-api-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: automation-preflight-api-acceptance-pack
  slug: automation-preflight-api-acceptance-pack
  url: https://artifacts.apis.io/automation-preflight-api/skills/automation-preflight-api-acceptance-pack.md
- name: automation-preflight-api-integration-preflight
  slug: automation-preflight-api-integration-preflight
  url: https://artifacts.apis.io/automation-preflight-api/skills/automation-preflight-api-integration-preflight.md
slug: automation-preflight-api
tags:
- Automation
- Integration
- Developer Tools
- Readiness
- Testing
- URL Analysis
- Web Scraping
- Agent Tools
- Quality Assurance
- Site Audit
- A2A
website: https://tinyopsstudio.com/
---
