---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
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
- description: API discovered via GraphQL endpoint at https://gimmemetal.com/api/graphql; no machine-readable spec available.
  name: Gimme Media API
  slug: gimme-media-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/gimmeradio-com/overlays/gimmeradio-com-graphql-introspection-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gimmeradio-com-graphql-introspection-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gimmeradio-com/llms/gimmeradio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gimmeradio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gimmeradio-com/well-known/gimmeradio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gimmeradio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gimmeradio-com/hosts/gimmeradio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gimmeradio-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gimmemetal.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gimmemetal.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://gimmemetal.com/blogs/news/gimme-s-community-lives-on
- group: company
  title: ''
  type: Blog
  url: https://gimmemetal.com/pages/blog
- group: auth
  href: https://artifacts.apis.io/gimmeradio-com/security/gimmeradio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gimmeradio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gimmeradio.com/
- group: commercial
  href: https://artifacts.apis.io/gimmeradio-com/terms/gimmeradio-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gimmeradio-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gimmeradio-com/privacy/gimmeradio-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gimmeradio-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gimmeradio-com/eligibility/gimmeradio-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gimmeradio-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gimmeradio-com/ai-preferences/gimmeradio-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gimmeradio-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gimmeradio-com/data-license/gimmeradio-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gimmeradio-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: GraphQL endpoint exists at https://gimmemetal.com/api/graphql but no schema document is published.
  evidence:
  - status: 200
    url: https://gimmemetal.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: 'Gimme Media is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by techstars) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.shopify.com/s/files/1/2151/5265/files/GM-LOGO.png?v=1723044054
layout: provider
modified: '2026-10-29'
name: Gimme Media
nav: Providers
network: true
overview: 'Gimme Media is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Vinyl, Metal Music, Collection, Vinyl Club, and Bundles.


  Gimme Media''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gimmeradio-com/gimmeradio-com-2026-11-03T132827.png
security:
- kind: authentication
  name: Gimme Media Authentication
  slug: gimmeradio-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Gimme Media Domain Security
  slug: gimmeradio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gimmeradio-com
tags:
- Vinyl
- Metal Music
- Collection
- Vinyl Club
- Bundles
website: https://gimmeradio.com/
---
