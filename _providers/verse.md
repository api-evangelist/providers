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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated backend API for Verse, served at api.verse.inc over the Connect RPC protocol (gRPC-compatible; advertises Connect-Protocol-Version and Authorization headers, and OPTIONS/GET/POST/PATCH/D
  name: Verse API
  slug: verse-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://verse.inc/category/guides/
- group: company
  title: ''
  type: Website
  url: https://verse.inc/
- group: auth
  href: https://artifacts.apis.io/verse/well-known/verse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verse-security.txt
- group: agent
  href: https://artifacts.apis.io/verse/well-known/verse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verse-well-known.yml
- group: auth
  href: https://artifacts.apis.io/verse/security/verse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verse/well-known/verse-security.txt
  title: ''
  type: Security
  url: well-known/verse-security.txt
- group: auth
  href: https://artifacts.apis.io/verse/security/verse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verse-domain-security.yml
created: '2026-07-17'
description: 'Verse (verse.inc) is a private company backed by Bessemer Venture Partners, surfaced into the API Evangelist network from Bessemer''s portfolio. Its public marketing site is served entirely behind a Cloudflare bot challenge, so the product and sector could not be independently characterized from the site itself during enrichment. What is verifiable: Verse operates a live, authenticated backend API at api.verse.inc built on the Connect RPC protocol (a gRPC-compatible framework — the host advertises the Connect-Protocol-Version header and OPTIONS/GET/POST/PATCH/DELETE methods), fronted by Google infrastructure, and it publishes an RFC 9116 security.txt naming a security contact. No public OpenAPI, developer docs, SDKs, or MCP server were discoverable. Sector remains undetermined pending further research.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/verse.png
layout: provider
modified: '2026-07-21'
name: Verse
nav: Providers
network: true
overview: 'Verse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Connect RPC, gRPC, Bessemer Portfolio, and Cloudflare.


  Verse''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 7.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verse/verse-2026-09-02T165815.png
security:
- kind: domain-security
  name: Verse Domain Security
  slug: verse-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Verse Vulnerability Disclosure
  slug: verse-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: verse
tags:
- Company
- Connect RPC
- gRPC
- Bessemer Portfolio
- Cloudflare
website: https://verse.inc/
---
