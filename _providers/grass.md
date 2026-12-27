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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Grass platform, referenced from the Gitbook docs.
  name: Grass API
  slug: grass-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/grass/llms/grass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grass-llms.txt
- group: other
  href: https://artifacts.apis.io/grass/hosts/grass-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grass-hosts.yml
- group: other
  href: https://artifacts.apis.io/grass/vendors/grass-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grass-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.grass.io/register?referralCode=GRASS
- group: auth
  href: https://artifacts.apis.io/grass/security/grass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grass.io
- group: docs
  title: ''
  type: Documentation
  url: https://grass-foundation.gitbook.io/grass-docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grass.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grass.io/terms-and-conditions/
coverage:
  checked: '2026-12-03'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://grass-foundation.gitbook.io/grass-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Grass is a platform that rewards users for sharing their unused internet bandwidth. The service runs in the background on desktop, mobile, or as a Chrome extension, automatically allocating unused bandwidth to earn rewards. It emphasizes privacy and security, offering users control over data usage and providing a dashboard to track earnings. Grass claims to have over 8.5 million users worldwide and positions itself as a simple, trustworthy way to monetize idle internet capacity while maintaining user experience.
image: https://www.grass.io/uploads/aeo-c972eafad5.png
layout: provider
modified: '2026-12-02'
name: Grass
nav: Providers
network: true
overview: 'Grass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bandwidth Sharing, Rewards, Privacy, and Security.


  Grass'' developer surface includes signup flow, documentation, and 7 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grass/grass-2026-12-08T213137.png
security:
- kind: domain-security
  name: Grass Domain Security
  slug: grass-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grass
tags:
- Company
- Bandwidth Sharing
- Rewards
- Privacy
- Security
- Internet
website: https://www.grass.io
---
