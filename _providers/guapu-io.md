---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/guapu-io/security/guapu-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/guapu-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/guapu-io/llms/guapu-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guapu-io-llms.txt
- group: other
  href: https://artifacts.apis.io/guapu-io/a2a/guapu-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/guapu-io-a2a.yml
- group: other
  href: https://artifacts.apis.io/guapu-io/hosts/guapu-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/guapu-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/guapu-io/vendors/guapu-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/guapu-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plixana.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plixana.com/privacy
- group: auth
  href: https://artifacts.apis.io/guapu-io/security/guapu-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guapu-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guapu-io/security/guapu-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guapu-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guapu.io/
coverage:
  checked: '2026-12-25'
  detail: guapu.io no longer operates as its own provider -- https://guapu.io/ 308-redirects to https://plixana.com/, the Plixana CRM already catalogued as plixana-com, so every API surface found (REST v1, MCP, A2A) belongs to that successor record.
  evidence:
  - status: 308
    url: https://guapu.io/
  - status: 200
    url: https://plixana.com/
  - status: 200
    url: https://plixana.com/api/v1/openapi
  reason: defunct
  state: none
created: '2026-12-25'
description: guapu.io is a retired domain of Plixana, the AI-native CRM for small and mid-sized businesses in Latin America operated by MENDEZ GROWTH CONSULTING - FZCO (Dubai). Every request to https://guapu.io/ now returns a 308 redirect to https://plixana.com/, and guapu.io/.well-known/security.txt resolves to Plixana's own file naming hi@plixana.com. The company, its REST API (https://plixana.com/api/v1), its remote MCP server and its A2A agent card are profiled under the plixana-com record; this record is kept only as a pointer to that successor.
image: https://plixana.com/opengraph-image.png?opengraph-image.06d3.fliac3xs.png
layout: provider
modified: '2026-12-25'
name: guapu.io
nav: Providers
network: true
overview: guapu.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, WhatsApp, Artificial Intelligence, and Latin America.
random_paper: 7
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: guapu.io Domain Security
  slug: guapu-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: guapu.io Vulnerability Disclosure
  slug: guapu-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: guapu-io
tags:
- Company
- CRM
- WhatsApp
- Artificial Intelligence
- Latin America
website: https://guapu.io/
---
