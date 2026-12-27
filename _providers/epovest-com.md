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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Measure how AI assistants answer the questions your market asks, and shape those answers.
  name: Epovest API
  slug: epovest-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/epovest-com/rules/epovest-com-rules.yml
  title: ''
  type: Spectral
  url: rules/epovest-com-rules.yml
- group: design
  href: https://artifacts.apis.io/epovest-com/json-ld/epovest-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/epovest-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/epovest-com/vocabulary/epovest-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/epovest-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/epovest-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/epovest-com/data-model/epovest-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/epovest-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/epovest-com/security/epovest-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/epovest-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epovest-com/authentication/epovest-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epovest-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/epovest-com/errors/epovest-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/epovest-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/epovest-com/conformance/epovest-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epovest-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/epovest-com/llms/epovest-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epovest-com-llms.txt
- group: build
  href: https://artifacts.apis.io/epovest-com/mcp/epovest-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/epovest-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/epovest-com/mcp/epovest-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/epovest-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/epovest-com/well-known/epovest-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/epovest-com-security.txt
- group: agent
  href: https://artifacts.apis.io/epovest-com/well-known/epovest-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epovest-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/epovest-com/hosts/epovest-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epovest-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/epovest-com/vendors/epovest-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epovest-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://epovest.com/en/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epovest.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://epovest.com/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epovest.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://epovest.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://app.epovest.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Epovest
- group: auth
  href: https://artifacts.apis.io/epovest-com/security/epovest-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/epovest-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epovest-com/security/epovest-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epovest-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epovest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://epovest.com/docs/api.md
- group: docs
  title: ''
  type: APIReference
  url: https://epovest.com/docs/openapi.json
created: '2026-11-07'
description: Epovest provides an AI visibility platform that tracks how large language models mention your brand across multiple AI services. It offers tools to monitor, improve, and manage AI‑generated reputations, with features like method canon, tracking, surfaces, and competitor analysis. Users can view pricing, register, and integrate via a public API documented at https://epovest.com/docs/api.md.
image: https://epovest.com/assets/images/og-default-Vh3h85Z.png
jsonld:
- class_count: 72
  name: Epovest Com Context
  property_count: 239
  slug: epovest-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.epovest.com requiring an API key.
  name: Epovest MCP Server
  slug: epovest-com-mcp-yml
modified: '2026-11-07'
name: Epovest
nav: Providers
network: true
overview: 'Epovest publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Reputation, Platform, Analytics, and Company.


  The Epovest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Epovest''s developer surface includes authentication, support, pricing, documentation, API reference, and 23 more developer resources.'
plans:
- name: Epovest Plans Pricing
  plan_count: 0
  slug: epovest-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Epovest API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 6
  slug: epovest-com-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.38
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 17.5
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Epovest Authentication
  slug: epovest-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Epovest Domain Security
  slug: epovest-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Epovest Vulnerability Disclosure
  slug: epovest-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: epovest-com-create-and-start-tracker
  slug: epovest-com-create-and-start-tracker
  url: https://artifacts.apis.io/epovest-com/skills/epovest-com-create-and-start-tracker.md
- name: epovest-com-logbook-management
  slug: epovest-com-logbook-management
  url: https://artifacts.apis.io/epovest-com/skills/epovest-com-logbook-management.md
- name: epovest-com-manage-surface
  slug: epovest-com-manage-surface
  url: https://artifacts.apis.io/epovest-com/skills/epovest-com-manage-surface.md
- name: epovest-com-support-contact-and-view
  slug: epovest-com-support-contact-and-view
  url: https://artifacts.apis.io/epovest-com/skills/epovest-com-support-contact-and-view.md
slug: epovest-com
tags:
- Artificial Intelligence
- Reputation
- Platform
- Analytics
- Company
website: https://epovest.com/
---
