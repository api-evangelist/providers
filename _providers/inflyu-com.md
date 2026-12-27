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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Inflyu Agentic Access
  operation_count: 4
  slug: inflyu-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://inflyu.com
  baseurl_source: declared
  description: The Public API from Inflyu — 4 operation(s) for public.
  name: Inflyu Public API
  slug: inflyu-com-public-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/inflyu-com/agentic-access/inflyu-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inflyu-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/inflyu-com/rules/inflyu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/inflyu-com-rules.yml
- group: design
  href: https://artifacts.apis.io/inflyu-com/conformance/inflyu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inflyu-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inflyu-com/llms/inflyu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inflyu-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/inflyu-com/well-known/inflyu-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inflyu-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/inflyu-com/hosts/inflyu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inflyu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/inflyu-com/vendors/inflyu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inflyu-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inflyu.com/terms
- group: operate
  title: ''
  type: Support
  url: https://inflyu.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inflyu.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://inflyu.com/pricing
- group: start
  title: ''
  type: Login
  url: https://inflyu.com/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://inflyu.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://inflyu.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://inflyu.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://inflyu.com/ai-library/plant-filled-specialty-coffee-bar-with-pour-over-setup-4
- group: docs
  title: ''
  type: APIReference
  url: https://inflyu.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/inflyu-com/security/inflyu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inflyu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inflyu.com/
created: '2026-11-12'
description: Inflyu provides an AI studio for creating images, videos, ads and effects using top AI models. Users can generate AI influencers, consistent characters, and edit media with packs starting at $2.99 and plans from $9.99, offering 20 free credits for new users.
image: https://inflyu.com/opengraph-image
layout: provider
modified: '2026-11-12'
name: Inflyu
nav: Providers
network: true
overview: 'Inflyu publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Image Creation, Audio Tools, Influencer Tools, and Content Creation.


  The Inflyu catalog on APIs.io includes 1 Spectral governance ruleset.


  Inflyu''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, API reference, and 13 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Inflyu API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: inflyu-com-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 35.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/inflyu-com/inflyu-com-2026-12-08T220512.png
security:
- kind: domain-security
  name: Inflyu Domain Security
  slug: inflyu-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inflyu-com
tags:
- Image Creation
- Audio Tools
- Influencer Tools
- Content Creation
website: https://inflyu.com/
---
