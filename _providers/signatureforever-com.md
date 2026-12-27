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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Signature Forever API provides tools to create and audit email signatures, list templates, and retrieve pricing information.
  name: Signature Forever API
  slug: signature-forever-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/signatureforever-com/plans/signatureforever-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signatureforever-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/signatureforever-com/llms/signatureforever-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signatureforever-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/signatureforever-com/mcp/signatureforever-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signatureforever-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/signatureforever-com/hosts/signatureforever-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signatureforever-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/signatureforever-com/vendors/signatureforever-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signatureforever-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signatureforever.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signatureforever.com/privacidad
- group: commercial
  title: ''
  type: Pricing
  url: https://signatureforever.com/en/pricing
- group: auth
  href: https://artifacts.apis.io/signatureforever-com/security/signatureforever-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signatureforever-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signatureforever.com/
coverage:
  checked: '2026-11-24'
  detail: Provider offers a pricing page but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: error
    url: https://api.signatureforever.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Signature Forever provides a SaaS platform that lets users create professional email signatures in minutes. It offers customizable templates, AI‑assisted design, and compatibility with major email clients such as Gmail, Outlook, and Apple Mail. Users can manage signatures for individuals or teams, with image hosting that ensures permanent availability. Plans include free, per‑user, and enterprise options, and the service emphasizes ease of use, branding consistency, and secure image storage.
image: https://signatureforever.com/og-card.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at signatureforever.com.
  name: Signature Forever MCP Server
  slug: signatureforever-com-mcp-yml
modified: '2026-11-24'
name: Signature Forever
nav: Providers
network: true
overview: 'Signature Forever is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Signature, Software-as-a-Service, Templates, Artificial Intelligence, and Team.


  Signature Forever''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Signature Forever Plans Pricing
  plan_count: 11
  slug: signatureforever-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Signature Forever Domain Security
  slug: signatureforever-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: signatureforever-com
tags:
- Email Signature
- Software-as-a-Service
- Templates
- Artificial Intelligence
- Team
website: https://signatureforever.com/
---
