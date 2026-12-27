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
  band: human-only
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
    markdown_negotiation: na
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://ediscoverydecoder.com/security-policy
- group: agent
  href: https://artifacts.apis.io/ediscoverydecoder-com/llms/ediscoverydecoder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ediscoverydecoder-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ediscoverydecoder-com/mcp/ediscoverydecoder-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ediscoverydecoder-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ediscoverydecoder-com/well-known/ediscoverydecoder-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ediscoverydecoder-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ediscoverydecoder-com/well-known/ediscoverydecoder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ediscoverydecoder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ediscoverydecoder-com/hosts/ediscoverydecoder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ediscoverydecoder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ediscoverydecoder-com/vendors/ediscoverydecoder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ediscoverydecoder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ediscoverydecoder.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ediscoverydecoder.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://ediscoverydecoder.com/news/
- group: company
  title: ''
  type: Blog
  url: https://ediscoverydecoder.com/blog/
- group: auth
  href: https://artifacts.apis.io/ediscoverydecoder-com/security/ediscoverydecoder-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ediscoverydecoder-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ediscoverydecoder-com/security/ediscoverydecoder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ediscoverydecoder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ediscoverydecoder.com/
coverage:
  checked: '2026-11-06'
  detail: The site is a JavaScript‑rendered Next.js application with no machine‑readable OpenAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://ediscoverydecoder.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: eDiscovery Decoder provides AI‑enhanced eDiscovery news, analysis, and TAR calculators. The site aggregates public legal, regulatory, and AI‑governance sources, filters for relevance to eDiscovery, TAR, AI‑assisted review, privilege, preservation, and validation, and ranks items by freshness, impact, source quality, and topic fit. It offers a daily briefing, newsletter, glossary, and articles to help legal teams stay informed without legal advice.
image: https://ediscoverydecoder.com/opengraph-image/?v=1793977211182
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ediscoverydecoder.com.
  name: eDiscovery Decoder MCP Server
  slug: ediscoverydecoder-com-mcp-yml
modified: '2026-11-06'
name: eDiscovery Decoder
nav: Providers
network: true
overview: 'eDiscovery Decoder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include eDiscovery, Artificial Intelligence, Legal Tech, News, and Analytics.


  eDiscovery Decoder''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 70.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eDiscovery Decoder Domain Security
  slug: ediscoverydecoder-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: eDiscovery Decoder Vulnerability Disclosure
  slug: ediscoverydecoder-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ediscoverydecoder-com
tags:
- eDiscovery
- Artificial Intelligence
- Legal Tech
- News
- Analytics
website: https://ediscoverydecoder.com/
---
