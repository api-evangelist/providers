---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: GrowVib Agentic Access
  operation_count: 16
  slug: growvib-com-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.growvib.com
  baseurl_source: declared
  description: The Agent payments API from GrowVib — 9 operation(s) for agent payments.
  name: GrowVib Agent payments API
  slug: growvib-com-agent-payments-api
- baseURL: https://api.growvib.com
  baseurl_source: declared
  description: Anonymous catalog reads. No credentials, per-IP rate limited.
  name: GrowVib Catalog API
  slug: growvib-com-catalog-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/growvib-com/capabilities/growvib-com-capability-edges.yml
  title: GrowVib Business Capability Map
  type: CapabilityMap
  url: capabilities/growvib-com-capability-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://growvib.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/growvib-com/agentic-access/growvib-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/growvib-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/growvib-com/rules/growvib-com-rules.yml
  title: ''
  type: Spectral
  url: rules/growvib-com-rules.yml
- group: design
  href: https://artifacts.apis.io/growvib-com/json-ld/growvib-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/growvib-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/growvib-com/vocabulary/growvib-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/growvib-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/growvib-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/growvib-com/data-model/growvib-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/growvib-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/growvib-com/changelog/growvib-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/growvib-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/growvib-com/conventions/growvib-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/growvib-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/growvib-com/conventions/growvib-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/growvib-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/growvib-com/authentication/growvib-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/growvib-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/growvib-com/errors/growvib-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/growvib-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/growvib-com/conformance/growvib-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/growvib-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/growvib-com/llms/growvib-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growvib-com-llms.txt
- group: other
  href: https://artifacts.apis.io/growvib-com/a2a/growvib-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/growvib-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/growvib-com/mcp/growvib-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/growvib-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/growvib-com/well-known/growvib-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/growvib-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/growvib-com/hosts/growvib-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growvib-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/growvib-com/vendors/growvib-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growvib-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://growvib.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://growvib.com/status
- group: start
  title: ''
  type: SignUp
  url: https://app.growvib.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growvib.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://growvib.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/growvib
- group: auth
  href: https://artifacts.apis.io/growvib-com/security/growvib-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growvib-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growvib.com/
- group: company
  title: ''
  type: Blog
  url: https://growvib.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/growvib/agent-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://growvib.com/.well-known/agent-skills/index.json
created: '2026-11-10'
description: GrowVib provides a social media marketing (SMM) panel that lets users purchase services such as Instagram followers, TikTok views, YouTube subscribers, and Telegram post promotion. The platform offers bulk ordering, drip‑feed delivery, live tracking, and integrates with a Telegram bot and MCP client for automated quoting and ordering. It supports over 55 platforms with pricing per thousand engagements and includes tiered discounts. The service is accessible via a web dashboard and a public API without requiring traditional API keys.
image: https://growvib.com/og-home.png
json_schemas:
- name: AgentOrder
  property_count: 15
  slug: growvib-com-agent-order
- name: ServiceDetail
  property_count: 17
  slug: growvib-com-service-detail
- name: Service
  property_count: 16
  slug: growvib-com-service
jsonld:
- class_count: 6
  name: Growvib Com Context
  property_count: 48
  slug: growvib-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.growvib.com.
  name: GrowVib MCP Server
  slug: growvib-com-mcp-yml
modified: '2026-11-10'
name: GrowVib
nav: Providers
network: true
overview: 'GrowVib publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent payments API and Catalog API. Tagged areas include SMM, Social Media, Marketing, Automation, and Telegram.


  The GrowVib catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GrowVib''s developer surface includes API reference, changelog, authentication, signup flow, engineering blog, and 26 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: GrowVib API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 3
  slug: growvib-com-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.9
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 70.1
    developer_ergonomics: 27.2
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/growvib-com/growvib-com-2026-12-08T213446.png
security:
- kind: authentication
  name: GrowVib Authentication
  slug: growvib-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GrowVib Domain Security
  slug: growvib-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: growvib-com
tags:
- SMM
- Social Media
- Marketing
- Automation
- Telegram
website: https://growvib.com/
---
