---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Wavelength Agentic Access
  operation_count: 19
  slug: wavelengthflow-com-agentic-access
  summary_line: 19 operations · 11 acting
api_count: 1
apis:
- baseURL: https://lnzcwfswvljbijqszxxn.supabase.co/functions/v1/api/v1
  baseurl_source: declared
  description: The Account API from Wavelength, for account.
  name: Wavelength Account API
  slug: wavelengthflow-com-account-api
- baseURL: https://lnzcwfswvljbijqszxxn.supabase.co/functions/v1/api/v1
  baseurl_source: declared
  description: The AI API from Wavelength, for ai.
  name: Wavelength AI API
  slug: wavelengthflow-com-ai-api
- baseURL: https://lnzcwfswvljbijqszxxn.supabase.co/functions/v1/api/v1
  baseurl_source: declared
  description: The Flows API from Wavelength, for flows.
  name: Wavelength Flows API
  slug: wavelengthflow-com-flows-api
- baseURL: https://lnzcwfswvljbijqszxxn.supabase.co/functions/v1/api/v1
  baseurl_source: declared
  description: The Mpp API from Wavelength, for mpp.
  name: Wavelength Mpp API
  slug: wavelengthflow-com-mpp-api
- baseURL: https://lnzcwfswvljbijqszxxn.supabase.co/functions/v1/api/v1
  baseurl_source: declared
  description: The Organization API from Wavelength, for organization.
  name: Wavelength Organization API
  slug: wavelengthflow-com-organization-api
- baseURL: https://lnzcwfswvljbijqszxxn.supabase.co/functions/v1/api/v1
  baseurl_source: declared
  description: The Sharing API from Wavelength, for sharing.
  name: Wavelength Sharing API
  slug: wavelengthflow-com-sharing-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/wavelengthflow-com/capabilities/wavelengthflow-com-capability-edges.yml
  title: Wavelength Business Capability Map
  type: CapabilityMap
  url: capabilities/wavelengthflow-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wavelengthflow-com/agentic-access/wavelengthflow-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wavelengthflow-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wavelengthflow-com/plans/wavelengthflow-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wavelengthflow-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wavelengthflow-com/rules/wavelengthflow-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wavelengthflow-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wavelengthflow-com/json-ld/wavelengthflow-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wavelengthflow-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wavelengthflow-com/vocabulary/wavelengthflow-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wavelengthflow-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wavelengthflow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wavelengthflow-com/data-model/wavelengthflow-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wavelengthflow-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://wavelengthflow.com/security.html
- group: design
  href: https://artifacts.apis.io/wavelengthflow-com/errors/wavelengthflow-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wavelengthflow-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wavelengthflow-com/conformance/wavelengthflow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wavelengthflow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wavelengthflow-com/llms/wavelengthflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wavelengthflow-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wavelengthflow-com/a2a/wavelengthflow-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wavelengthflow-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/wavelengthflow-com/well-known/wavelengthflow-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wavelengthflow-com-security.txt
- group: auth
  href: https://artifacts.apis.io/wavelengthflow-com/well-known/wavelengthflow-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wavelengthflow-com-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/wavelengthflow-com/well-known/wavelengthflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wavelengthflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wavelengthflow-com/hosts/wavelengthflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wavelengthflow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wavelengthflow-com/vendors/wavelengthflow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wavelengthflow-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wavelengthflow.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wavelengthflow.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://wavelengthflow.com/pricing.html
- group: auth
  href: https://artifacts.apis.io/wavelengthflow-com/scopes/wavelengthflow-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wavelengthflow-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/wavelengthflow-com/authentication/wavelengthflow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wavelengthflow-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wavelengthflow-com/security/wavelengthflow-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wavelengthflow-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wavelengthflow-com/security/wavelengthflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wavelengthflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wavelengthflow.com/
created: '2026-11-28'
description: Wavelength provides a voice‑to‑diagram tool that creates editable process flowcharts from live conversation or uploaded transcripts. It is used by sales engineers, solution architects, technical project managers, and consultants during discovery workshops, demos, architecture reviews, onboarding, and operations meetings. The service integrates with Zoom, Microsoft Teams, Google Meet, Salesforce, HubSpot, Slack, Jira, Notion, Claude, ChatGPT, and Zapier, and offers a free tier with up to three saved flows and a paid Pro plan at $7 per month.
image: https://wavelengthflow.com/og-home-classic.png
json_schemas:
- name: AuditList
  property_count: 2
  slug: wavelengthflow-com-audit-list
- name: Deleted
  property_count: 2
  slug: wavelengthflow-com-deleted
- name: FlowInput
  property_count: 6
  slug: wavelengthflow-com-flow-input
- name: FlowList
  property_count: 5
  slug: wavelengthflow-com-flow-list
- name: FlowResponse
  property_count: 1
  slug: wavelengthflow-com-flow-response
- name: Publish
  property_count: 1
  slug: wavelengthflow-com-publish
jsonld:
- class_count: 10
  name: Wavelengthflow Com Context
  property_count: 29
  slug: wavelengthflow-com-context
layout: provider
modified: '2026-11-28'
name: Wavelength
nav: Providers
network: true
overview: 'Wavelength publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, AI API, Flows API, and 3 more. Tagged areas include Voice to Diagram, Process Mapping, Sales Engineering, solution architecture, and Integration.


  The Wavelength catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wavelength''s developer surface includes pricing, authentication, and 24 more developer resources.'
plans:
- name: Wavelength Plans Pricing
  plan_count: 2
  slug: wavelengthflow-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Wavelength API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 4
  slug: wavelengthflow-com-rules
scopes:
- name: Wavelength Scopes
  scope_count: 1
  slug: wavelengthflow-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.38
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 17.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wavelength Authentication
  slug: wavelengthflow-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Wavelength Domain Security
  slug: wavelengthflow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wavelength Vulnerability Disclosure
  slug: wavelengthflow-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: create-flow
  slug: create-flow
  url: https://artifacts.apis.io/wavelengthflow-com/skills/create-flow.md
slug: wavelengthflow-com
tags:
- Voice to Diagram
- Process Mapping
- Sales Engineering
- solution architecture
- Integration
- Workflow Automation
website: https://wavelengthflow.com/
---
