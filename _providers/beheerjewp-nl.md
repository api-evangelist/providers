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
- group: agent
  href: https://artifacts.apis.io/beheerjewp-nl/well-known/beheerjewp-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beheerjewp-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/beheerjewp-nl/hosts/beheerjewp-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beheerjewp-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/beheerjewp-nl/vendors/beheerjewp-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beheerjewp-nl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/beheerjewp-nl/security/beheerjewp-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beheerjewp-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beheerjewp.nl/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://beheerjewp.nl/wordpress-mcp
- group: docs
  title: ''
  type: Documentation
  url: https://beheerjewp.nl/wordpress-mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://beheerjewp.nl/start
- group: operate
  title: ''
  type: Support
  url: https://beheerjewp.nl/hulp
- group: company
  title: ''
  type: Blog
  url: https://beheerjewp.nl/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://beheerjewp.nl/prijzen
- group: start
  title: ''
  type: SignUp
  url: https://beheerjewp.nl/start
- group: start
  title: ''
  type: Login
  url: https://beheerjewp.nl/inloggen
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beheerjewp.nl/voorwaarden
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beheerjewp.nl/privacy
- group: commercial
  href: https://artifacts.apis.io/beheerjewp-nl/terms/beheerjewp-nl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beheerjewp-nl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beheerjewp-nl/privacy/beheerjewp-nl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beheerjewp-nl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beheerjewp-nl/eligibility/beheerjewp-nl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beheerjewp-nl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beheerjewp-nl/ai-preferences/beheerjewp-nl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beheerjewp-nl-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: The provider website offers no public developer program or API documentation, and all spec discovery attempts returned 404 or no content.
  evidence:
  - status: 404
    url: https://beheerjewp.nl/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: Beheer je WP is a Dutch SaaS service that lets users manage their WordPress sites through AI chat assistants such as Claude, ChatGPT, Codex and Grok. Users can add a website, install a plugin, connect their preferred AI, and approve changes via natural language. The platform offers a free tier for one site and paid plans for multiple sites, emphasizing privacy and security. It is operated by Samautomation, a Dutch company (KvK 68369492) based in Wognum.
image: https://beheerjewp.nl/assets/beheerjewp-social-1200x630.png
layout: provider
modified: '2026-11-02'
name: Samautomation
nav: Providers
network: true
overview: 'Samautomation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include WordPress, Artificial Intelligence, ChatGPT, Claude, and Dutch.


  Samautomation''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Samautomation Domain Security
  slug: beheerjewp-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beheerjewp-nl
tags:
- WordPress
- Artificial Intelligence
- ChatGPT
- Claude
- Dutch
- Software-as-a-Service
website: https://beheerjewp.nl/
---
