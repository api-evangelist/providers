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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/xperi/hosts/xperi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xperi-hosts.yml
- group: build
  href: https://artifacts.apis.io/xperi/integrations/xperi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/xperi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xperi/vendors/xperi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xperi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://investor.xperi.com/news/default.aspx
- group: other
  title: ''
  type: Leadership
  url: https://investor.xperi.com/governance/leadership/default.aspx
- group: company
  title: ''
  type: Website
  url: https://xperi.com
- group: company
  title: ''
  type: Blog
  url: https://xperi.com/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xperi.com/privacy_policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xperi.com/terms-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TiVo
- group: auth
  href: https://artifacts.apis.io/xperi/security/xperi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xperi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/xperi/llms/xperi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xperi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/xperi/terms/xperi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xperi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xperi/privacy/xperi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xperi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xperi/eligibility/xperi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xperi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/xperi/data-license/xperi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xperi-data-license.yml
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec was found on the API host.
  evidence:
  - status: error
    url: https://api.xperi.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'Xperi Inc. (NYSE: XPER) is an entertainment technology company whose licensed technologies power audio, video, and media discovery experiences across connected cars, consumer electronics, pay-TV, and streaming media platforms. Its brands include DTS immersive audio, HD Radio digital broadcast radio, IMAX Enhanced certification, and the TiVo video platform. Xperi ships its technologies to automakers, device makers, and video providers through commercial licensing and integration programs rather than a public developer API; no public developer portal or API documentation was found, though its TiVo engineering organization maintains an open-source presence on GitHub.'
image: https://xperi.com/wp-content/uploads/2022/05/xperi-logo-small.svg
layout: provider
modified: '2026-07-21'
name: Xperi
nav: Providers
network: true
overview: 'Xperi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Entertainment, Media, Audio, Connected Vehicles, and Consumer Electronics.


  Xperi''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xperi/xperi-2026-09-02T171146.png
security:
- kind: domain-security
  name: Xperi Domain Security
  slug: xperi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xperi
tags:
- Entertainment
- Media
- Audio
- Connected Vehicles
- Consumer Electronics
- Streaming
- Television
- Digital Radio
website: https://xperi.com
---
