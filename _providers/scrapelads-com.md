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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://scrapelads.com/blog/youtube-transcript-api-ip-blocked/
- group: agent
  href: https://artifacts.apis.io/scrapelads-com/llms/scrapelads-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrapelads-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scrapelads-com/well-known/scrapelads-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrapelads-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrapelads-com/hosts/scrapelads-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapelads-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrapelads-com/vendors/scrapelads-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrapelads-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scrapelads-com/security/scrapelads-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapelads-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrapelads.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scrapelads.com/how-to/
- group: docs
  title: ''
  type: APIReference
  url: https://scrapelads.com/mcp-server/
- group: start
  title: ''
  type: GettingStarted
  url: https://scrapelads.com/how-to/
- group: operate
  title: ''
  type: Support
  url: https://scrapelads.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapelads.com/terms/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://scrapelads.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ScrapeLads provides pay‑per‑result web data tools for creators, marketers and AI teams. It offers 24 data extractors that run on Apify, delivering JSON or CSV without requiring platform API keys. Products include TikTok profile scraping, YouTube email finding, video transcript generation, Google Maps data extraction, and more, all priced per result rather than per request.
layout: provider
modified: '2026-11-23'
name: ScrapeLads
nav: Providers
network: true
overview: 'ScrapeLads is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Extraction, AI Tools, Pay-per-result, Web Scraping, and Marketing.


  ScrapeLads'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, and 7 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 13.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScrapeLads Domain Security
  slug: scrapelads-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scrapelads-com
tags:
- Data Extraction
- AI Tools
- Pay-per-result
- Web Scraping
- Marketing
website: https://scrapelads.com/
---
