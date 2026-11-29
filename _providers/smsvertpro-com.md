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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: API for sending SMS messages, as documented in the developer portal.
  name: SMS Vert Pro API
  slug: sms-vert-pro-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/smsvertpro-com/llms/smsvertpro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smsvertpro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/smsvertpro-com/mcp/smsvertpro-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smsvertpro-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smsvertpro-com/well-known/smsvertpro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smsvertpro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/smsvertpro-com/hosts/smsvertpro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smsvertpro-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/smsvertpro-com/security/smsvertpro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smsvertpro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smsvertpro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.smsvertpro.com/api/doc-v2.php
- group: docs
  title: ''
  type: APIReference
  url: https://www.smsvertpro.com/api/doc-v2.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smsvertpro.com/tarifs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smsvertpro.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smsvertpro.com/politique-de-confidentialite/
- group: operate
  title: ''
  type: Support
  url: https://www.smsvertpro.com/contact/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://www.smsvertpro.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SMS Vert Pro is a French SaaS platform founded in 2009 that provides businesses with a robust SMS marketing and transactional messaging service. It offers API integration, bulk SMS routing, RCS enriched messages, and white‑label solutions, all hosted on French data centers. The service emphasizes quick delivery, no‑contract pricing, and human support, targeting merchants, professionals, municipalities, and developers.
layout: provider
mcp_servers:
- description: Remote MCP server at smsvertpro.com.
  name: SMS Vert Pro MCP Server
  slug: smsvertpro-com-mcp-yml
modified: '2026-11-24'
name: SMS Vert Pro
nav: Providers
network: true
overview: 'SMS Vert Pro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Marketing, Messaging, and France.


  SMS Vert Pro''s developer surface includes documentation, API reference, pricing, support, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    base: 14.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 21.4
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SMS Vert Pro Domain Security
  slug: smsvertpro-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smsvertpro-com
tags:
- SMS
- Marketing
- Messaging
- France
website: https://smsvertpro.com/
---
