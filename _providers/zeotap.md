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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: most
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
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Zeotap Agentic Access
  operation_count: 3
  slug: zeotap-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 3
apis:
- baseURL: https://api.zeotap.com
  baseurl_source: declared
  description: Zeotap CDP Profile API for writing and searching user profiles.
  name: Zeotap Profile API
  slug: zeotap-profile-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/zeotap/capabilities/zeotap-capability-edges.yml
  title: Zeotap Business Capability Map
  type: CapabilityMap
  url: capabilities/zeotap-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zeotap/agentic-access/zeotap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zeotap-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zeotap/rate-limits/zeotap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zeotap-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zeotap/rules/zeotap-rules.yml
  title: ''
  type: Spectral
  url: rules/zeotap-rules.yml
- group: design
  href: https://artifacts.apis.io/zeotap/json-ld/zeotap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zeotap-context.jsonld
- group: design
  href: https://artifacts.apis.io/zeotap/vocabulary/zeotap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zeotap-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zeotap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zeotap/data-model/zeotap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zeotap-data-model.yml
- group: auth
  href: https://artifacts.apis.io/zeotap/authentication/zeotap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zeotap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zeotap/scopes/zeotap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zeotap-scopes.yml
- group: design
  href: https://artifacts.apis.io/zeotap/errors/zeotap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zeotap-problem-types.yml
- group: other
  href: https://artifacts.apis.io/zeotap/overlays/zeotap-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zeotap-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zeotap/mcp/zeotap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zeotap-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zeotap/well-known/zeotap-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zeotap-status-security.txt
- group: operate
  href: https://artifacts.apis.io/zeotap/changelog/zeotap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zeotap-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zeotap.com/
- group: design
  href: https://artifacts.apis.io/zeotap/conformance/zeotap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeotap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zeotap/llms/zeotap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeotap-llms.txt
- group: other
  href: https://artifacts.apis.io/zeotap/a2a/zeotap-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zeotap-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zeotap/well-known/zeotap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeotap-well-known.yml
- group: other
  href: https://artifacts.apis.io/zeotap/hosts/zeotap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zeotap-hosts.yml
- group: other
  href: https://artifacts.apis.io/zeotap/vendors/zeotap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zeotap-vendors.yml
- group: build
  href: https://artifacts.apis.io/zeotap/packages/zeotap-packages.yml
  title: ''
  type: SDKs
  url: packages/zeotap-packages.yml
- group: build
  href: https://artifacts.apis.io/zeotap/packages/zeotap-packages.yml
  title: ''
  type: Packages
  url: packages/zeotap-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.zeotap.com`
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeotap
- group: auth
  href: https://artifacts.apis.io/zeotap/security/zeotap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zeotap-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zeotap/security/zeotap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeotap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeotap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zeotap.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zeotap.com/api-reference/profile/write-user-profile-data.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zeotap.com/articles/get-started-guide/getting-started.md
- group: operate
  title: ''
  type: Support
  url: https://zeotap.com/support/
- group: company
  title: ''
  type: Blog
  url: https://zeotap.com/about-us/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeotap.com/legal-hub/master-services-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeotap.com/product-privacy-policy
- group: commercial
  href: https://artifacts.apis.io/zeotap/terms/zeotap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zeotap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zeotap/compliance/zeotap-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zeotap-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.zeotap.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.zeotap.com/.well-known/skills/index.json
created: '2026-10-28'
description: Zeotap provides an AI-powered Customer Data Platform that helps enterprise brands unify first-party data, resolve identities at scale, and activate audiences across clouds and stacks. The platform includes data ingestion, identity resolution, audience building, omnichannel activation, and an AI layer (ZeoAI) for automated data mapping and predictive modeling. It emphasizes privacy, compliance, and flexible deployment options (managed or composable).
json_schemas:
- name: ProfileRequest
  property_count: 3
  slug: zeotap-profile-request
- name: ProfileResponseArray
  property_count: 0
  slug: zeotap-profile-response-array
jsonld:
- class_count: 2
  name: Zeotap Context
  property_count: 4
  slug: zeotap-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.zeotap.com.
  name: Zeotap MCP Server
  slug: zeotap-mcp-yml
modified: '2026-10-28'
name: Zeotap
nav: Providers
network: true
overview: 'Zeotap publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Profile API. Tagged areas include Company, Artificial Intelligence, Customer Data Platform, Data Integration, and Identity Resolution.


  The Zeotap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zeotap''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 33 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 2
  name: Zeotap Rate Limits
  slug: zeotap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Zeotap API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: zeotap-rules
scopes:
- name: Zeotap Scopes
  scope_count: 3
  slug: zeotap-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 15.1
      score: 35.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.9
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.8
    catalog_earned_first_party: 8.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 41.6
    developer_ergonomics: 64.4
    discoverability: 86.7
    operational_transparency: 47.6
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/zeotap/zeotap-2026-11-03T150501.png
security:
- kind: authentication
  name: Zeotap Authentication
  slug: zeotap-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zeotap Domain Security
  slug: zeotap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zeotap Trust Center
  slug: zeotap-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR, CSA STAR
skill_count: 3
skills:
- name: delete-profiles
  slug: zeotap-delete-profiles
  url: https://artifacts.apis.io/zeotap/skills/zeotap-delete-profiles.md
- name: search-profiles
  slug: zeotap-search-profiles
  url: https://artifacts.apis.io/zeotap/skills/zeotap-search-profiles.md
- name: write-profile
  slug: zeotap-write-profile
  url: https://artifacts.apis.io/zeotap/skills/zeotap-write-profile.md
slug: zeotap
tags:
- Company
- Artificial Intelligence
- Customer Data Platform
- Data Integration
- Identity Resolution
website: https://zeotap.com/
---
