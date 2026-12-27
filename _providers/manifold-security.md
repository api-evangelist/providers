---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Manifold Security Agentic Access
  operation_count: 17
  slug: manifold-security-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://{tenant}.app.manifoldsecurity.io/api/management/v1
  baseurl_source: declared
  description: The prices model usage is costed at, and reports of what it cost. Answers 404 where cost tracking is not enabled.
  name: Manifold Security Cost API
  slug: manifold-security-cost-api
- baseURL: https://{tenant}.app.manifoldsecurity.io/api/management/v1
  baseurl_source: declared
  description: Enrolled device fleet (list, disable/enable, revoke/reactivate). Proxied to auth-api.
  name: Manifold Security Devices API
  slug: manifold-security-devices-api
- baseURL: https://{tenant}.app.manifoldsecurity.io/api/management/v1
  baseurl_source: declared
  description: Policies evaluated against agent activity, and the violations they produce.
  name: Manifold Security Governance API
  slug: manifold-security-governance-api
- baseURL: https://{tenant}.app.manifoldsecurity.io/api/management/v1
  baseurl_source: declared
  description: Threat findings.
  name: Manifold Security Threats API
  slug: manifold-security-threats-api
artifact_total: 21
common:
- group: build
  href: https://artifacts.apis.io/manifold-security/integrations/manifold-security-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/manifold-security-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/manifold-security/agentic-access/manifold-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/manifold-security-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/manifold-security/rules/manifold-security-rules.yml
  title: ''
  type: Spectral
  url: rules/manifold-security-rules.yml
- group: design
  href: https://artifacts.apis.io/manifold-security/json-ld/manifold-security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/manifold-security-context.jsonld
- group: design
  href: https://artifacts.apis.io/manifold-security/vocabulary/manifold-security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/manifold-security-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/manifold-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/manifold-security/data-model/manifold-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/manifold-security-data-model.yml
- group: operate
  href: https://artifacts.apis.io/manifold-security/changelog/manifold-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/manifold-security-changelog.yml
- group: design
  href: https://artifacts.apis.io/manifold-security/conventions/manifold-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/manifold-security-conventions.yml
- group: operate
  href: https://artifacts.apis.io/manifold-security/lifecycle/manifold-security-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/manifold-security-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/manifold-security/lifecycle/manifold-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/manifold-security-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/manifold-security/errors/manifold-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/manifold-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/manifold-security/conformance/manifold-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manifold-security-conformance.yml
- group: other
  href: https://artifacts.apis.io/manifold-security/hosts/manifold-security-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/manifold-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/manifold-security/vendors/manifold-security-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/manifold-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/manifold-security/packages/manifold-security-packages.yml
  title: ''
  type: SDKs
  url: packages/manifold-security-packages.yml
- group: build
  href: https://artifacts.apis.io/manifold-security/packages/manifold-security-packages.yml
  title: ''
  type: Packages
  url: packages/manifold-security-packages.yml
- group: auth
  href: https://artifacts.apis.io/manifold-security/scopes/manifold-security-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/manifold-security-scopes.yml
- group: auth
  href: https://artifacts.apis.io/manifold-security/authentication/manifold-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/manifold-security-authentication.yml
- group: auth
  href: https://artifacts.apis.io/manifold-security/security/manifold-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manifold-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.manifold.security
- group: docs
  title: ''
  type: Documentation
  url: https://www.manifold.security/guides
- group: docs
  title: Management API reference
  type: Documentation
  url: https://docs.manifoldsecurity.io/api-reference/management-api
- group: company
  title: ''
  type: Blog
  url: https://www.manifold.security/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.manifold.security/press
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.manifold.security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.manifold.security/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.manifold.security/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/manifold-security
created: '2026-12-21'
description: 'Manifold Security is a runtime AI-agent security platform for enterprises, giving security teams visibility and control over the agents their workforce runs across endpoints, the browser, SaaS and cloud. The company was founded by the team behind the open-source LLM Guard firewall (first acquired by Protect AI and later acquired by Palo Alto Networks), and its platform is organised around three motions: Discover every agent and its AI supply chain, Assess the configurations, tools and MCP servers each agent can reach, and Act at runtime to enforce policies on agent actions. Manifold also publishes the Agent Incident Ledger of publicly disclosed rogue-agent incidents and open-sources Chicane, a web-application decoy built to trap autonomous attack agents.'
image: https://www.manifold.security/_next/static/media/social-card.26fjcivn_ga_q.png
json_schemas:
- name: CostModelsReport
  property_count: 6
  slug: manifold-security-cost-models-report
- name: GovernancePolicyCreate
  property_count: 11
  slug: manifold-security-governance-policy-create
- name: GovernancePolicyUpdate
  property_count: 11
  slug: manifold-security-governance-policy-update
- name: ListPrice
  property_count: 5
  slug: manifold-security-list-price
- name: NegotiatedRate
  property_count: 9
  slug: manifold-security-negotiated-rate
- name: NegotiatedRateWrite
  property_count: 4
  slug: manifold-security-negotiated-rate-write
jsonld:
- class_count: 35
  name: Manifold Security Context
  property_count: 85
  slug: manifold-security-context
layout: provider
modified: '2026-12-24'
name: Manifold Security
nav: Providers
network: true
overview: 'Manifold Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cost API, Devices API, Governance API, and 1 more. Tagged areas include AI Agents, AI Security, Runtime Security, Agent Governance, and MCP.


  The Manifold Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Manifold Security''s developer surface includes changelog, authentication, documentation, engineering blog, and 25 more developer resources.'
random_paper: 15
rate_limits:
- limit_count: 0
  name: Manifold Security Rate Limits
  slug: manifold-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Manifold Security API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 7
  slug: manifold-security-rules
scopes:
- name: Manifold Security Scopes
  scope_count: 7
  slug: manifold-security-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.51
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 32.0
    discoverability: 67.9
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Manifold Security Authentication
  slug: manifold-security-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Manifold Security Domain Security
  slug: manifold-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: author-and-manage-a-governance-policy
  slug: manifold-security-author-a-governance-policy
  url: https://artifacts.apis.io/manifold-security/skills/manifold-security-author-a-governance-policy.md
- name: review-model-cost-and-budget-policies
  slug: manifold-security-review-cost-and-budget-policies
  url: https://artifacts.apis.io/manifold-security/skills/manifold-security-review-cost-and-budget-policies.md
- name: set-negotiated-model-rates-for-cost-tracking
  slug: manifold-security-set-negotiated-model-rates
  url: https://artifacts.apis.io/manifold-security/skills/manifold-security-set-negotiated-model-rates.md
- name: tune-a-threat-detection-rule
  slug: manifold-security-tune-a-threat-detection-rule
  url: https://artifacts.apis.io/manifold-security/skills/manifold-security-tune-a-threat-detection-rule.md
slug: manifold-security
tags:
- AI Agents
- AI Security
- Runtime Security
- Agent Governance
- MCP
- Cybersecurity
- Endpoint Security
- Enterprise Security
website: https://www.manifold.security
---
