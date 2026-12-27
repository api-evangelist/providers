---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_server: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint for Telesherpa agents, documented at the developer docs.
  name: Telesherpa MCP
  slug: telesherpa-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/telesherpa-com/plans/telesherpa-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telesherpa-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/telesherpa-com/conformance/telesherpa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telesherpa-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/telesherpa-com/llms/telesherpa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telesherpa-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/telesherpa-com/well-known/telesherpa-com-telesherpa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telesherpa-com-telesherpa-security.txt
- group: auth
  href: https://artifacts.apis.io/telesherpa-com/well-known/telesherpa-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telesherpa-com-security.txt
- group: auth
  href: https://artifacts.apis.io/telesherpa-com/well-known/telesherpa-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telesherpa-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/telesherpa-com/well-known/telesherpa-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telesherpa-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/telesherpa-com/well-known/telesherpa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telesherpa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/telesherpa-com/hosts/telesherpa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telesherpa-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.telesherpa.com/en/security
- group: start
  title: ''
  type: Login
  url: https://app.telesherpa.com/en/ontouser/user/login
- group: auth
  href: https://artifacts.apis.io/telesherpa-com/security/telesherpa-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/telesherpa-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/telesherpa-com/security/telesherpa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telesherpa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telesherpa.com/
- group: company
  title: ''
  type: Blog
  url: https://www.telesherpa.com/en/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://www.telesherpa.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telesherpa.com/en/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telesherpa.com/en/agb
coverage:
  checked: '2026-11-26'
  detail: Documentation is provided as HTML pages without a published OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://www.telesherpa.com/de/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Telesherpa GmbH provides an agentic ontology platform that connects enterprise systems into a shared operational picture. Through its MCP‑native architecture, it enables AI agents to observe, correlate, and trigger workflows across ERP, CRM, ticketing, sensor and document sources without data migration. The platform emphasizes traceable actions, human‑in‑the‑loop approvals, and real‑time monitoring, offering capabilities such as data integration, modeling of assets and contracts, and automated incident response.
image: https://www.telesherpa.com/kopf.png
layout: provider
modified: '2026-11-26'
name: Telesherpa
nav: Providers
network: true
overview: 'Telesherpa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Integration, and Operational Intelligence.


  Telesherpa''s developer surface includes engineering blog, documentation, and 16 more developer resources.'
plans:
- name: Telesherpa Plans Pricing
  plan_count: 3
  slug: telesherpa-com-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 24.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Telesherpa Domain Security
  slug: telesherpa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Telesherpa Vulnerability Disclosure
  slug: telesherpa-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: telesherpa-com
tags:
- Company
- Artificial Intelligence
- AI Agents
- Integration
- Operational Intelligence
- MCP
website: https://www.telesherpa.com/
---
