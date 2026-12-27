---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: FixMyPlant Agentic Access
  operation_count: 12
  slug: fixmyplant-io-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- description: Remote streamable-HTTP Model Context Protocol server exposing the toxicity lookup, product and pricing information, checkout links, site search and key usage as MCP tools.
  name: FixMyPlant MCP Server
  slug: fixmyplant-mcp
- baseURL: https://fixmyplant.io
  baseurl_source: declared
  description: The account API from FixMyPlant, for account.
  name: FixMyPlant Account API
  slug: fixmyplant-io-account-api
- baseURL: https://fixmyplant.io
  baseurl_source: declared
  description: The actions API from FixMyPlant, for actions.
  name: FixMyPlant Actions API
  slug: fixmyplant-io-actions-api
- baseURL: https://fixmyplant.io
  baseurl_source: declared
  description: The Agent Api API from FixMyPlant, for agent api.
  name: FixMyPlant Agent API
  slug: fixmyplant-io-agent-api-api
- baseURL: https://fixmyplant.io
  baseurl_source: declared
  description: The Mcp API from FixMyPlant, for mcp.
  name: FixMyPlant MCP API
  slug: fixmyplant-io-mcp-api
- baseURL: https://fixmyplant.io
  baseurl_source: declared
  description: The Pricing API from FixMyPlant, for pricing.
  name: FixMyPlant Pricing API
  slug: fixmyplant-io-pricing-api
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/fixmyplant-io/well-known/fixmyplant-io-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fixmyplant-io-status-security.txt
- group: agent
  href: https://artifacts.apis.io/fixmyplant-io/agentic-access/fixmyplant-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fixmyplant-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fixmyplant-io/rate-limits/fixmyplant-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fixmyplant-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fixmyplant-io/plans/fixmyplant-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixmyplant-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fixmyplant-io/rules/fixmyplant-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fixmyplant-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fixmyplant-io/json-ld/fixmyplant-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fixmyplant-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fixmyplant-io/vocabulary/fixmyplant-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixmyplant-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fixmyplant-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fixmyplant-io/data-model/fixmyplant-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fixmyplant-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fixmyplant-io/changelog/fixmyplant-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fixmyplant-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fixmyplant-io/conventions/fixmyplant-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fixmyplant-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fixmyplant-io/conventions/fixmyplant-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fixmyplant-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fixmyplant-io/security/fixmyplant-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fixmyplant-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fixmyplant-io/security/fixmyplant-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fixmyplant-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eliteaiempire.com/status/
- group: design
  href: https://artifacts.apis.io/fixmyplant-io/lifecycle/fixmyplant-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fixmyplant-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fixmyplant-io/errors/fixmyplant-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fixmyplant-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fixmyplant-io/conformance/fixmyplant-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixmyplant-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fixmyplant-io/llms/fixmyplant-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixmyplant-io-llms.txt
- group: other
  href: https://artifacts.apis.io/fixmyplant-io/a2a/fixmyplant-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fixmyplant-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/fixmyplant-io/mcp/fixmyplant-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fixmyplant-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fixmyplant-io/mcp/fixmyplant-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fixmyplant-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fixmyplant-io/well-known/fixmyplant-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fixmyplant-io-security.txt
- group: agent
  href: https://artifacts.apis.io/fixmyplant-io/well-known/fixmyplant-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixmyplant-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fixmyplant-io/hosts/fixmyplant-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fixmyplant-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixmyplant-io/vendors/fixmyplant-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fixmyplant-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://fixmyplant.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/fixmyplant-io/authentication/fixmyplant-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixmyplant-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fixmyplant-io/security/fixmyplant-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fixmyplant-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fixmyplant-io/security/fixmyplant-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixmyplant-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixmyplant.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fixmyplant.io/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://fixmyplant.io/agents
- group: company
  title: ''
  type: Blog
  url: https://fixmyplant.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://fixmyplant.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://fixmyplant.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://fixmyplant.io/support
- group: start
  title: ''
  type: SignUp
  url: https://fixmyplant.io/register
- group: start
  title: ''
  type: Login
  url: https://fixmyplant.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixmyplant.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixmyplant.io/privacy
- group: other
  title: ''
  type: Leadership
  url: https://fixmyplant.io/team
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fixmyplant.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://fixmyplant.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://fixmyplant.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://fixmyplant.io/privacy
created: '2026-12-25'
description: 'FixMyPlant is a free plant-care web app from Elite AI Holdings LLC (Santa Clara, California) that identifies plants, diagnoses plant problems from photos, writes care guides and watering schedules, and maintains a pet-toxicity list checked against the ASPCA toxic and non-toxic plants list. It publishes an agent surface on fixmyplant.io: an OpenAPI 3.1 contract, a remote streamable-HTTP MCP server, an A2A agent card, an MCP server card and llms.txt. The toxicity lookup needs no key; care guides and usage need a scoped bearer key.'
image: https://fixmyplant.io/static/brand/fixmyplant/og-1200x630.png
jsonld:
- class_count: 1
  name: Fixmyplant Io Context
  property_count: 1
  slug: fixmyplant-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at fixmyplant.io requiring an API key; 8 tools listed.
  name: FixMyPlant MCP Server
  slug: fixmyplant
modified: '2026-12-25'
name: FixMyPlant
nav: Providers
network: true
overview: 'FixMyPlant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Actions API, Agent API, and 3 more. Tagged areas include Company, Plants, Gardening, Plant Identification, and Pet Safety.


  The FixMyPlant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FixMyPlant''s developer surface includes changelog, API reference, authentication, documentation, getting-started guide, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: FixMyPlant Plans Pricing
  plan_count: 1
  slug: fixmyplant-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: FixMyPlant Rate Limits
  slug: fixmyplant-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: FixMyPlant API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: fixmyplant-io-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.24
      facet: regulatory
      mean: 15.1
      score: 50.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.39
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 57.2
    developer_ergonomics: 48.3
    discoverability: 86.7
    operational_transparency: 66.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FixMyPlant Authentication
  slug: fixmyplant-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FixMyPlant Domain Security
  slug: fixmyplant-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FixMyPlant Vulnerability Disclosure
  slug: fixmyplant-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FixMyPlant Trust Center
  slug: fixmyplant-io-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: check-plant-toxicity
  slug: fixmyplant-io-check-plant-toxicity
  url: https://artifacts.apis.io/fixmyplant-io/skills/fixmyplant-io-check-plant-toxicity.md
- name: get-plant-care-guide
  slug: fixmyplant-io-get-care-guide
  url: https://artifacts.apis.io/fixmyplant-io/skills/fixmyplant-io-get-care-guide.md
slug: fixmyplant-io
tags:
- Company
- Plants
- Gardening
- Plant Identification
- Pet Safety
- Artificial Intelligence
- MCP
- Consumer App
website: https://fixmyplant.io/
---
