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
- description: API for BoldVoice accent training platform
  name: BoldVoice API
  slug: boldvoice-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/boldvoice/llms/boldvoice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boldvoice-llms.txt
- group: other
  href: https://artifacts.apis.io/boldvoice/hosts/boldvoice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boldvoice-hosts.yml
- group: other
  href: https://artifacts.apis.io/boldvoice/vendors/boldvoice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boldvoice-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boldvoice.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boldvoice.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://boldvoice.com/blog
- group: auth
  href: https://artifacts.apis.io/boldvoice/security/boldvoice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boldvoice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boldvoice.com
coverage:
  checked: '2026-12-13'
  detail: No public API documentation or machine‑readable contract was found; attempts to fetch OpenAPI at https://api.boldvoice.com/openapi.json returned 503.
  evidence:
  - status: 503
    url: https://api.boldvoice.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-11'
description: BoldVoice is an American accent training app that helps non‑native English speakers improve their pronunciation and speaking confidence. Using video lessons from Hollywood accent coaches and AI‑driven instant feedback, users can practice and refine their speech. The platform offers a free 7‑day trial and integrates with mobile apps for iOS and Android, aiming to make clear, confident communication accessible to a global audience.
image: https://boldvoice.com/images/og-image.png
layout: provider
modified: '2026-12-11'
name: BoldVoice
nav: Providers
network: true
overview: 'BoldVoice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accent Training, Artificial Intelligence, Language Learning, and Mobile App.


  BoldVoice''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 8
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
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BoldVoice Domain Security
  slug: boldvoice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boldvoice
tags:
- Company
- Accent Training
- Artificial Intelligence
- Language Learning
- Mobile App
website: https://boldvoice.com
---
