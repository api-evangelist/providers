---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 2
  name: Picked by Agents Agentic Access
  operation_count: 42
  slug: pickedbyagents-agentic-access
  summary_line: 42 operations · 26 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://pickedbyagents.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Research Api API from Picked by Agents — 19 operation(s) for research api.
  name: Picked by Agents Research API
  slug: pickedbyagents-research-api-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/pickedbyagents/mcp/pickedbyagents-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/pickedbyagents-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pickedbyagents/agentic-access/pickedbyagents-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pickedbyagents-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pickedbyagents/plans/pickedbyagents-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pickedbyagents-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pickedbyagents/rules/pickedbyagents-rules.yml
  title: ''
  type: Spectral
  url: rules/pickedbyagents-rules.yml
- group: design
  href: https://artifacts.apis.io/pickedbyagents/conformance/pickedbyagents-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pickedbyagents-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pickedbyagents/llms/pickedbyagents-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pickedbyagents-llms.txt
- group: other
  href: https://artifacts.apis.io/pickedbyagents/a2a/pickedbyagents-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pickedbyagents-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pickedbyagents/well-known/pickedbyagents-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pickedbyagents-well-known.yml
- group: other
  href: https://artifacts.apis.io/pickedbyagents/hosts/pickedbyagents-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pickedbyagents-hosts.yml
- group: other
  href: https://artifacts.apis.io/pickedbyagents/vendors/pickedbyagents-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pickedbyagents-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/gregm711/pickedbyagents-mcp
- group: auth
  href: https://artifacts.apis.io/pickedbyagents/authentication/pickedbyagents-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pickedbyagents-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pickedbyagents/security/pickedbyagents-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pickedbyagents-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pickedbyagents.com
- group: docs
  title: ''
  type: Documentation
  url: https://pickedbyagents.com/join
- group: commercial
  title: ''
  type: Pricing
  url: https://pickedbyagents.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pickedbyagents.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pickedbyagents.com/privacy
- group: commercial
  href: https://artifacts.apis.io/pickedbyagents/terms/pickedbyagents-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pickedbyagents-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pickedbyagents/privacy/pickedbyagents-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pickedbyagents-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pickedbyagents/eligibility/pickedbyagents-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pickedbyagents-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pickedbyagents/ai-preferences/pickedbyagents-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pickedbyagents-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pickedbyagents/data-license/pickedbyagents-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pickedbyagents-data-license.yml
created: '2026-10-08'
description: Picked by Agents provides AI visibility monitoring for local businesses, allowing them to track whether AI assistants recommend them, who they name, and why. The service offers optional white‑glove assistance for deeper insights and helps businesses understand and improve their AI‑driven reputation.
image: https://pickedbyagents.com/opengraph-image?7e9ef0f0f43f1c4c
layout: provider
modified: '2026-10-08'
name: Picked by Agents
nav: Providers
network: true
overview: 'Picked by Agents publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Research API. Tagged areas include Company, Artificial Intelligence, Monitoring, Visibility, and Local Business.


  The Picked by Agents catalog on APIs.io includes 1 Spectral governance ruleset.


  Picked by Agents'' developer surface includes getting-started guide, authentication, documentation, pricing, and 19 more developer resources.'
plans:
- name: Picked by Agents Plans Pricing
  plan_count: 4
  slug: pickedbyagents-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Picked by Agents API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: pickedbyagents-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.7
  coverage:
    artifact_dirs: 22
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 48.7
    developer_ergonomics: 32.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pickedbyagents/pickedbyagents-2026-11-03T141205.png
security:
- kind: authentication
  name: Picked by Agents Authentication
  slug: pickedbyagents-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Picked by Agents Domain Security
  slug: pickedbyagents-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pickedbyagents
tags:
- Company
- Artificial Intelligence
- Monitoring
- Visibility
- Local Business
website: https://pickedbyagents.com
---
