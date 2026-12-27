---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server for Confetto, Trueplace's AI mock interviewer for medical school, residency and other health-program admissions. Tools search the interview question bank, start vo
  name: Confetto MCP Server
  slug: confetto-mcp
- description: Remote Model Context Protocol server for Soreno, Trueplace's AI voice interview practice app for consulting, investment banking and other business roles. Tools search the case and question library, st
  name: Soreno MCP Server
  slug: soreno-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/trueplace/plans/trueplace-soreno-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trueplace-soreno-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trueplace/llms/trueplace-confetto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trueplace-confetto-llms.txt
- group: commercial
  href: https://artifacts.apis.io/trueplace/plans/trueplace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trueplace-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/trueplace/authentication/trueplace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trueplace-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trueplace/scopes/trueplace-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trueplace-scopes.yml
- group: agent
  href: https://artifacts.apis.io/trueplace/llms/trueplace-soreno-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trueplace-soreno-llms.txt
- group: agent
  href: https://artifacts.apis.io/trueplace/well-known/trueplace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trueplace-well-known.yml
- group: other
  href: https://artifacts.apis.io/trueplace/hosts/trueplace-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trueplace-hosts.yml
- group: build
  href: https://artifacts.apis.io/trueplace/integrations/trueplace-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trueplace-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trueplace/vendors/trueplace-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trueplace-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://trueplace.ca/
- group: auth
  href: https://artifacts.apis.io/trueplace/security/trueplace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trueplace-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.confetto.ai/plans
- group: commercial
  title: ''
  type: Pricing
  url: https://soreno.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.confetto.ai/articles
- group: company
  title: ''
  type: Blog
  url: https://soreno.ai/articles
- group: start
  title: ''
  type: Login
  url: https://app.confetto.ai/
- group: start
  title: ''
  type: Login
  url: https://app.soreno.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.confetto.ai/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soreno.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.confetto.ai/privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soreno.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.confetto.ai/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://chatgpt.com/plugins/plugin_asdk_app_6abf39b76e808191bbd5eb09b0bd2d33
- group: build
  title: ''
  type: Integrations
  url: https://chatgpt.com/plugins/plugin_asdk_app_6abf3af7591081918aca9347ff41783d
created: '2026-12-24'
description: 'Trueplace (Trueplace Technologies Inc) is a Y Combinator-backed company building real-time AI interviewers that prepare candidates for high-stakes interviews. It runs two products on one AI interviewer engine: Confetto, an AI mock interviewer for medical school, residency and other healthcare program interviews (plus Casper test practice), and Soreno, an AI voice interview practice app for consulting, investment banking, product management and MBA candidates. Both products expose a remote Model Context Protocol server, advertised through their own OAuth protected-resource metadata and used by their apps in ChatGPT.'
layout: provider
mcp_servers:
- description: Remote MCP server at app.confetto.ai; 11 tools listed.
  name: Trueplace MCP servers (Confetto + Soreno)
  slug: trueplace-mcp-servers-confetto-soreno
modified: '2026-12-24'
name: Trueplace
nav: Providers
network: true
overview: 'Trueplace is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Interview Preparation, Education, and Healthcare Admissions.


  Trueplace''s developer surface includes authentication, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Trueplace Plans Pricing
  plan_count: 3
  slug: trueplace-plans-pricing
- name: Trueplace Soreno Plans Pricing
  plan_count: 3
  slug: trueplace-soreno-plans-pricing
random_paper: 5
scopes:
- name: Trueplace Scopes
  scope_count: 2
  slug: trueplace-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 18.4
      score: 27.2
      weight: 0.15
    base: 24.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 71.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trueplace Authentication
  slug: trueplace-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Trueplace Domain Security
  slug: trueplace-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: trueplace
tags:
- Company
- Artificial Intelligence
- Interview Preparation
- Education
- Healthcare Admissions
- Consulting
- MCP
- Voice AI
website: https://trueplace.ca/
---
