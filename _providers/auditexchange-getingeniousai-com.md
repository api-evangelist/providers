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
  band: agent-aware
  dimensions:
    agent_card: false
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
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: AI Audit Exchange (Ingenious AI) Agentic Access
  operation_count: 7
  slug: auditexchange-getingeniousai-com-agentic-access
  summary_line: 7 operations · 2 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://auditexchange.getingeniousai.com
  baseurl_source: declared
  description: Programmatic read access to evidence rooms.
  name: AI Audit Exchange API
  slug: ai-audit-exchange-api
- baseURL: https://admt.getingeniousai.com
  baseurl_source: declared
  description: Automated decision-making notice kit API.
  name: ADMT API
  slug: admt-api
- baseURL: https://agentblock.getingeniousai.com
  baseurl_source: declared
  description: Classify a user-agent string against AgentBlock's database.
  name: AgentBlock API
  slug: agentblock-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/capabilities/auditexchange-getingeniousai-com-capability-edges.yml
  title: AI Audit Exchange (Ingenious AI) Business Capability Map
  type: CapabilityMap
  url: capabilities/auditexchange-getingeniousai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/agentic-access/auditexchange-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/auditexchange-getingeniousai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/plans/auditexchange-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auditexchange-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/rules/auditexchange-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/auditexchange-getingeniousai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/errors/auditexchange-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/auditexchange-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/conformance/auditexchange-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auditexchange-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/llms/auditexchange-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auditexchange-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/well-known/auditexchange-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/auditexchange-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/well-known/auditexchange-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/auditexchange-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/well-known/auditexchange-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auditexchange-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/hosts/auditexchange-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auditexchange-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/vendors/auditexchange-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auditexchange-getingeniousai-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://auditexchange.getingeniousai.com/security
- group: start
  title: ''
  type: Login
  url: https://auditexchange.getingeniousai.com/login
- group: auth
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/authentication/auditexchange-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auditexchange-getingeniousai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/auditexchange-getingeniousai-com/security/auditexchange-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auditexchange-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auditexchange.getingeniousai.com
- group: docs
  title: ''
  type: Documentation
  url: https://auditexchange.getingeniousai.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://auditexchange.getingeniousai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auditexchange.getingeniousai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auditexchange.getingeniousai.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://auditexchange.getingeniousai.com/contact
- group: company
  title: ''
  type: About
  url: https://auditexchange.getingeniousai.com/about
- group: company
  title: ''
  type: Blog
  url: https://getingeniousai.com
created: '2026-11-17'
description: AI Audit Exchange (Ingenious AI) provides a platform for AI audit evidence rooms, enabling auditors and AI developers to exchange standardized, hash‑sealed audit artifacts. Operating under California law, the service offers free audit rooms, a searchable auditor directory, and compliance with SB 1119 and CPPA. The site lists numerous sister‑service sub‑domains for specialized audit tools, and includes pricing, terms, privacy, and security information. It aims to streamline AI audit workflows and ensure transparent, verifiable records for regulatory and risk‑management purposes.
image: https://auditexchange.getingeniousai.com/static/hub-master.jpg
layout: provider
modified: '2026-11-17'
name: AI Audit Exchange (Ingenious AI)
nav: Providers
network: true
overview: 'AI Audit Exchange (Ingenious AI) publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: AI Audit Exchange API, ADMT API, and AgentBlock API. Tagged areas include Company, Artificial Intelligence, Audit, Platform, and California.


  The AI Audit Exchange (Ingenious AI) catalog on APIs.io includes 1 Spectral governance ruleset.


  AI Audit Exchange (Ingenious AI)''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 19 more developer resources.'
plans:
- name: AI Audit Exchange (Ingenious AI) Plans Pricing
  plan_count: 3
  slug: auditexchange-getingeniousai-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: AI Audit Exchange (Ingenious AI) API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: auditexchange-getingeniousai-com-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 50.4
    developer_ergonomics: 27.9
    discoverability: 96.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/auditexchange-getingeniousai-com/auditexchange-getingeniousai-com-2026-12-08T193249.png
security:
- kind: authentication
  name: AI Audit Exchange (Ingenious AI) Authentication
  slug: auditexchange-getingeniousai-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AI Audit Exchange (Ingenious AI) Domain Security
  slug: auditexchange-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auditexchange-getingeniousai-com
tags:
- Company
- Artificial Intelligence
- Audit
- Platform
- California
website: https://auditexchange.getingeniousai.com
---
