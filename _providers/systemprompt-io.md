---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: systemprompt.io Agentic Access
  operation_count: 6
  slug: systemprompt-io-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.systemprompt.io
  baseurl_source: declared
  description: API discovery and documentation endpoints
  name: systemprompt.io Discovery API
  slug: systemprompt-io-discovery-api
- baseURL: https://api.systemprompt.io
  baseurl_source: declared
  description: Health and readiness check endpoints
  name: systemprompt.io Health API
  slug: systemprompt-io-health-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/systemprompt-io/agentic-access/systemprompt-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/systemprompt-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/systemprompt-io/rate-limits/systemprompt-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/systemprompt-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/systemprompt-io/rules/systemprompt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/systemprompt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/systemprompt-io/json-ld/systemprompt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/systemprompt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/systemprompt-io/vocabulary/systemprompt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/systemprompt-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/systemprompt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/systemprompt-io/data-model/systemprompt-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/systemprompt-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/systemprompt-io/security/systemprompt-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/systemprompt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/systemprompt-io/authentication/systemprompt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/systemprompt-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/systemprompt-io/errors/systemprompt-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/systemprompt-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/systemprompt-io/conformance/systemprompt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/systemprompt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/systemprompt-io/llms/systemprompt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/systemprompt-io-llms.txt
- group: other
  href: https://artifacts.apis.io/systemprompt-io/a2a/systemprompt-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/systemprompt-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/systemprompt-io/well-known/systemprompt-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/systemprompt-io-security.txt
- group: agent
  href: https://artifacts.apis.io/systemprompt-io/well-known/systemprompt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/systemprompt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/systemprompt-io/hosts/systemprompt-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/systemprompt-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/systemprompt-io/vendors/systemprompt-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/systemprompt-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://systemprompt.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://systemprompt.io/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/systempromptio
- group: docs
  title: ''
  type: Documentation
  url: https://systemprompt.io/guides
- group: start
  href: https://systemprompt.io/documentation/getting-started
  title: ''
  type: GettingStarted
  url: https://systemprompt.io/documentation/getting-started?utm_source=llms_txt&utm_medium=ai_agent&utm_campaign=llms_txt
- group: auth
  href: https://artifacts.apis.io/systemprompt-io/security/systemprompt-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/systemprompt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/systemprompt-io/security/systemprompt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/systemprompt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://systemprompt.io/
created: '2026-11-26'
description: SystemPrompt.io provides enterprise AI governance solutions that let organizations control, audit, and enforce policies across AI models, tools, and data within their own infrastructure. The platform offers a self‑hosted control plane, integration with identity systems, compliance reporting, and extensible architecture for custom capabilities. It aims to help enterprises manage risk, ensure regulatory compliance, and maintain transparency in AI deployments.
image: https://systemprompt.io/files/images/og-image.jpg
json_schemas:
- name: ApiDiscovery
  property_count: 6
  slug: systemprompt-io-api-discovery
- name: DetailedHealthResponse
  property_count: 3
  slug: systemprompt-io-detailed-health-response
- name: HealthResponse
  property_count: 2
  slug: systemprompt-io-health-response
jsonld:
- class_count: 14
  name: Systemprompt Io Context
  property_count: 39
  slug: systemprompt-io-context
layout: provider
modified: '2026-11-26'
name: systemprompt.io
nav: Providers
network: true
overview: 'systemprompt.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and Health API. Tagged areas include Company, Artificial Intelligence, Governance, Enterprise, and Self-Hosted.


  The systemprompt.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  systemprompt.io''s developer surface includes authentication, documentation, getting-started guide, and 22 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 9
  name: systemprompt.io Rate Limits
  slug: systemprompt-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: systemprompt.io API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: systemprompt-io-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 42.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.45
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 34.3
    discoverability: 83.9
    operational_transparency: 42.9
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: systemprompt.io Authentication
  slug: systemprompt-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: systemprompt.io Domain Security
  slug: systemprompt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: systemprompt.io Vulnerability Disclosure
  slug: systemprompt-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: discovery-skill
  slug: systemprompt-io-discovery-skill
  url: https://artifacts.apis.io/systemprompt-io/skills/systemprompt-io-discovery-skill.md
slug: systemprompt-io
tags:
- Company
- Artificial Intelligence
- Governance
- Enterprise
- Self-Hosted
website: https://systemprompt.io/
---
