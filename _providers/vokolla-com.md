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
  href: https://artifacts.apis.io/vokolla-com/llms/vokolla-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vokolla-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vokolla-com/well-known/vokolla-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vokolla-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vokolla-com/hosts/vokolla-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vokolla-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vokolla-com/vendors/vokolla-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vokolla-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vokolla.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vokolla.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://vokolla.com/news
- group: start
  title: ''
  type: Login
  url: https://vokolla.com/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://vokolla.com/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://vokolla.com/guides
- group: company
  title: ''
  type: Blog
  url: https://vokolla.com/blog
- group: auth
  href: https://artifacts.apis.io/vokolla-com/security/vokolla-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vokolla-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vokolla.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://vokolla.com/api/mcp
  - status: 200
    url: https://vokolla.com/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: Vokolla offers a self‑service press release distribution platform that publishes a single release to 300‑500+ news, TV, radio and podcast outlets worldwide. It targets brands, companies, startups and researchers seeking SEO and AI‑search visibility, domain authority improvement, and geographic reach. Pricing starts at US$69 per release with optional AI drafting and reporting features.
image: https://vokolla.com/images/social-cover.jpg
layout: provider
modified: '2026-11-28'
name: Vokolla
nav: Providers
network: true
overview: 'Vokolla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Press Release Distribution, SEO, AI Search, and Brand Awareness.


  Vokolla''s developer surface includes getting-started guide, documentation, engineering blog, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: first-party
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
  name: Vokolla Domain Security
  slug: vokolla-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vokolla-com
tags:
- Press Release Distribution
- SEO
- AI Search
- Brand Awareness
website: https://vokolla.com/
---
