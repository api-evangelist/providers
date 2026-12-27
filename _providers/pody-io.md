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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/pody-io/plans/pody-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pody-io-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://pody.io/privacy
- group: agent
  href: https://artifacts.apis.io/pody-io/llms/pody-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pody-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pody-io/mcp/pody-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pody-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pody-io/well-known/pody-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pody-io-security.txt
- group: agent
  href: https://artifacts.apis.io/pody-io/well-known/pody-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pody-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pody-io/hosts/pody-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pody-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pody-io/vendors/pody-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pody-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pody.io/trust
- group: commercial
  title: ''
  type: Pricing
  url: https://pody.io/pricing
- group: auth
  href: https://artifacts.apis.io/pody-io/security/pody-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pody-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pody-io/security/pody-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pody-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pody.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pody.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pody.io/terms
- group: operate
  title: ''
  type: Support
  url: https://pody.io/contact
- group: company
  title: ''
  type: Blog
  url: https://pody.io/blog
coverage:
  checked: '2026-11-21'
  detail: No public API documentation or machine‑readable spec is available on the provider's site.
  evidence:
  - status: 200
    url: https://pody.io/
  reason: no-developer-program
  state: none
created: '2026-11-21'
description: MindSeller Ltd (Pody) provides an end‑to‑end platform for creating, editing, and publishing podcast and short‑form video content in Israel. Users can book recording studios, edit episodes with multi‑camera support, automatically generate reels with subtitles, design cover art, and schedule posts across social networks. The service offers a free tier with ten "podiz" credits and paid plans (Pro ₪97/mo, Max ₪197/mo) with higher limits. Contact support via WhatsApp or email.
image: https://pody.io/og-image.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at pody.io.
  name: MindSeller Ltd MCP Server
  slug: pody-io-mcp-yml
modified: '2026-11-21'
name: MindSeller Ltd
nav: Providers
network: true
overview: 'MindSeller Ltd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Podcasts, Video, Content Creation, Israel, and Software-as-a-Service.


  MindSeller Ltd''s developer surface includes pricing, support, engineering blog, and 14 more developer resources.'
plans:
- name: MindSeller Ltd Plans Pricing
  plan_count: 3
  slug: pody-io-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 68.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MindSeller Ltd Domain Security
  slug: pody-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MindSeller Ltd Vulnerability Disclosure
  slug: pody-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pody-io
tags:
- Podcasts
- Video
- Content Creation
- Israel
- Software-as-a-Service
- Company
website: https://pody.io/
---
