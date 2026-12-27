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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Postari provides an AI‑powered email marketing API accessible via JSON‑RPC at /api/mcp.
  name: Postari API
  slug: postari-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/postari-io/llms/postari-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postari-io-llms.txt
- group: other
  href: https://artifacts.apis.io/postari-io/a2a/postari-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/postari-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/postari-io/mcp/postari-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postari-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postari-io/well-known/postari-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postari-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/postari-io/hosts/postari-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postari-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/postari-io/vendors/postari-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postari-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/postari-io/security/postari-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postari-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postari.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://postari.io/precios
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postari.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postari.io/privacy
coverage:
  checked: '2026-11-21'
  detail: API redirects to login and requires bearer token, preventing public access.
  evidence:
  - status: 307
    url: https://postari.io/api
  reason: auth-required
  state: gated
created: '2026-11-21'
description: Postari is an AI‑powered email marketing platform built for Spanish‑speaking users. It offers automated email copywriting, list segmentation, deliverability optimization, and GDPR‑compliant sending. Users can start for free without a credit card, and the service runs on Resend infrastructure with DKIM, SPF and DMARC automatically configured.
image: https://postari.io/opengraph-image?594ba599a2eeeef8
layout: provider
mcp_servers:
- description: Remote MCP server at postari.io.
  name: Postari MCP Server
  slug: postari-io-mcp-yml
modified: '2026-11-21'
name: Postari
nav: Providers
network: true
overview: 'Postari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, Artificial Intelligence, Spanish, Software-as-a-Service, and GDPR.


  Postari''s developer surface includes pricing and 10 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 6.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 5.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Postari Domain Security
  slug: postari-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postari-io
tags:
- Email Marketing
- Artificial Intelligence
- Spanish
- Software-as-a-Service
- GDPR
website: https://postari.io/
---
