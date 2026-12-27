---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Nudgen Agentic Access
  operation_count: 37
  slug: nudgen-net-agentic-access
  summary_line: 37 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.nudgen.net
  baseurl_source: declared
  description: The AI API from Nudgen — 1 operation(s) for ai.
  name: Nudgen AI API
  slug: nudgen-net-ai-api
- baseURL: https://app.nudgen.net
  baseurl_source: declared
  description: The Brand settings API from Nudgen — 1 operation(s) for brand settings.
  name: Nudgen Brand settings API
  slug: nudgen-net-brand-settings-api
- baseURL: https://app.nudgen.net
  baseurl_source: declared
  description: The Campaigns API from Nudgen — 7 operation(s) for campaigns.
  name: Nudgen Campaigns API
  slug: nudgen-net-campaigns-api
- baseURL: https://app.nudgen.net
  baseurl_source: declared
  description: The Contacts API from Nudgen — 3 operation(s) for contacts.
  name: Nudgen Contacts API
  slug: nudgen-net-contacts-api
- baseURL: https://app.nudgen.net
  baseurl_source: declared
  description: The Identity API from Nudgen — 2 operation(s) for identity.
  name: Nudgen Identity API
  slug: nudgen-net-identity-api
- baseURL: https://app.nudgen.net
  baseurl_source: declared
  description: The Map Leads API from Nudgen — 7 operation(s) for map leads.
  name: Nudgen Map Leads API
  slug: nudgen-net-map-leads-api
- baseURL: https://app.nudgen.net
  baseurl_source: declared
  description: The Sending domains API from Nudgen — 5 operation(s) for sending domains.
  name: Nudgen Sending domains API
  slug: nudgen-net-sending-domains-api
- baseURL: https://app.nudgen.net
  baseurl_source: declared
  description: The Team API keys API from Nudgen — 2 operation(s) for team api keys.
  name: Nudgen Team API keys API
  slug: nudgen-net-team-api-keys-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/nudgen-net/capabilities/nudgen-net-capability-edges.yml
  title: Nudgen Business Capability Map
  type: CapabilityMap
  url: capabilities/nudgen-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nudgen-net/agentic-access/nudgen-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nudgen-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nudgen-net/plans/nudgen-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nudgen-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nudgen-net/rules/nudgen-net-rules.yml
  title: ''
  type: Spectral
  url: rules/nudgen-net-rules.yml
- group: design
  href: https://artifacts.apis.io/nudgen-net/json-ld/nudgen-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nudgen-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/nudgen-net/vocabulary/nudgen-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nudgen-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nudgen-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nudgen-net/data-model/nudgen-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nudgen-net-data-model.yml
- group: build
  href: https://artifacts.apis.io/nudgen-net/cli/nudgen-net-cli.yml
  title: ''
  type: CLI
  url: cli/nudgen-net-cli.yml
- group: auth
  href: https://artifacts.apis.io/nudgen-net/security/nudgen-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nudgen-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nudgen-net/authentication/nudgen-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nudgen-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/nudgen-net/errors/nudgen-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nudgen-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nudgen-net/conformance/nudgen-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nudgen-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nudgen-net/llms/nudgen-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nudgen-net-llms.txt
- group: other
  href: https://artifacts.apis.io/nudgen-net/a2a/nudgen-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nudgen-net-a2a.yml
- group: auth
  href: https://artifacts.apis.io/nudgen-net/well-known/nudgen-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nudgen-net-security.txt
- group: auth
  href: https://artifacts.apis.io/nudgen-net/well-known/nudgen-net-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nudgen-net-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/nudgen-net/well-known/nudgen-net-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nudgen-net-app-security.txt
- group: agent
  href: https://artifacts.apis.io/nudgen-net/well-known/nudgen-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nudgen-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/nudgen-net/hosts/nudgen-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nudgen-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/nudgen-net/vendors/nudgen-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nudgen-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://get.nudgen.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://get.nudgen.net/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://get.nudgen.net/pricing
- group: start
  title: ''
  type: Login
  url: https://app.nudgen.net/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nudgen-Marketing
- group: company
  title: ''
  type: Blog
  url: https://get.nudgen.net/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nudgen.net/en/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nudgen.net/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nudgen.net/api-reference/identity/get-current-user
- group: auth
  href: https://artifacts.apis.io/nudgen-net/security/nudgen-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nudgen-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nudgen-net/security/nudgen-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nudgen-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nudgen.net/
created: '2026-11-19'
description: Nudgen builds communication, identity, and payment infrastructure that turns AI agents into real-world participants. Their products include Mermail, a real inbox and wallet for agents; use402.io, a public attention market; GPTAd for conversational advertising; and a retention email platform. Nudgen aims to enable agents to connect, transact, and earn trust with transparent, programmable money movement and granular consent controls.
image: https://nudgen.net/opengraph-image.png?opengraph-image.3wn5g9ue52hqo.png
json_schemas:
- name: CreateCampaignRequest
  property_count: 14
  slug: nudgen-net-create-campaign-request
- name: LifetimeExecution
  property_count: 17
  slug: nudgen-net-lifetime-execution
- name: LifetimeTriggerRequest
  property_count: 5
  slug: nudgen-net-lifetime-trigger-request
- name: MapLeadImport
  property_count: 14
  slug: nudgen-net-map-lead-import
- name: MapLeadsSearchInput
  property_count: 7
  slug: nudgen-net-map-leads-search-input
- name: UpdateCampaignRequest
  property_count: 14
  slug: nudgen-net-update-campaign-request
jsonld:
- class_count: 33
  name: Nudgen Net Context
  property_count: 126
  slug: nudgen-net-context
layout: provider
modified: '2026-11-19'
name: Nudgen
nav: Providers
network: true
overview: 'Nudgen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including AI API, Brand settings API, Campaigns API, and 5 more. Tagged areas include Company, Artificial Intelligence, Payments, Identity, and Communications.


  The Nudgen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nudgen''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 26 more developer resources.'
plans:
- name: Nudgen Plans Pricing
  plan_count: 5
  slug: nudgen-net-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Nudgen API Rules
  rule_count: 50
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 3
  slug: nudgen-net-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 19.5
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.18
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 14.3
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nudgen Authentication
  slug: nudgen-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nudgen Domain Security
  slug: nudgen-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nudgen Vulnerability Disclosure
  slug: nudgen-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: nudgen-net-add-and-verify-sending-domain
  slug: nudgen-net-add-and-verify-sending-domain
  url: https://artifacts.apis.io/nudgen-net/skills/nudgen-net-add-and-verify-sending-domain.md
- name: nudgen-net-manage-team-api-keys
  slug: nudgen-net-manage-team-api-keys
  url: https://artifacts.apis.io/nudgen-net/skills/nudgen-net-manage-team-api-keys.md
slug: nudgen-net
tags:
- Company
- Artificial Intelligence
- Payments
- Identity
- Communications
website: https://nudgen.net/
---
