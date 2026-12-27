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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides REST endpoints for AI voice agents, appointment booking, lead generation and other services as described on the company website.
  name: Scaling Firm API
  slug: scaling-firm-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/scalingfirm-com/security/scalingfirm-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/scalingfirm-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/scalingfirm-com/llms/scalingfirm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalingfirm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scalingfirm-com/mcp/scalingfirm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scalingfirm-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/scalingfirm-com/well-known/scalingfirm-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scalingfirm-com-security.txt
- group: auth
  href: https://artifacts.apis.io/scalingfirm-com/well-known/scalingfirm-com-book-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scalingfirm-com-book-security.txt
- group: agent
  href: https://artifacts.apis.io/scalingfirm-com/well-known/scalingfirm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scalingfirm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scalingfirm-com/hosts/scalingfirm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scalingfirm-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/scalingfirm-com/security/scalingfirm-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scalingfirm-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scalingfirm-com/security/scalingfirm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalingfirm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scalingfirm.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scalingfirm.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scalingfirm.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://scalingfirm.com/blog
coverage:
  checked: '2026-11-23'
  detail: Company website provides marketing pages but no machine‑readable API specification was found despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://scalingfirm.com/openapi.json
  - status: 404
    url: https://scalingfirm.com/openapi.yaml
  - status: 404
    url: https://scalingfirm.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: The Scaling Firm (trading as SHINIMINI LTD) is a UK‑based growth partner offering AI voice agents, appointment‑booking software (TSF Booking), lead generation, web and app development, and a range of professional services. Founded in 2023, it serves small‑to‑medium businesses across the United Kingdom, providing integrated solutions that include REST APIs and MCP servers on every plan.
image: https://scalingfirm.com/assets/img/hero-home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at book.scalingfirm.com.
  name: The Scaling Firm MCP Server
  slug: scalingfirm-com-mcp-yml
modified: '2026-11-23'
name: The Scaling Firm
nav: Providers
network: true
overview: 'The Scaling Firm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Growth Partner, Artificial Intelligence, Appointment Booking, and Web Development.


  The Scaling Firm''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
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
  name: The Scaling Firm Domain Security
  slug: scalingfirm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: The Scaling Firm Vulnerability Disclosure
  slug: scalingfirm-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scalingfirm-com
tags:
- Company
- Growth Partner
- Artificial Intelligence
- Appointment Booking
- Web Development
website: https://scalingfirm.com/
---
