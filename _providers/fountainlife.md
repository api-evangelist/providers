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
- description: Public API information not available; no machine-readable contract discovered.
  name: Fountainlife API
  slug: fountainlife-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fountainlife/llms/fountainlife-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fountainlife-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fountainlife.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.fountainlife.com/support/home
- group: start
  title: ''
  type: SignUp
  url: https://www.fountainlife.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fountainlife.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.fountainlife.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.fountainlife.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fountainlife
- group: other
  href: https://artifacts.apis.io/fountainlife/hosts/fountainlife-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fountainlife-hosts.yml
- group: other
  href: https://artifacts.apis.io/fountainlife/vendors/fountainlife-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fountainlife-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fountainlife/security/fountainlife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fountainlife-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fountainlife.com
coverage:
  checked: '2026-12-22'
  detail: OpenAPI endpoint redirects to a sign‑in page requiring authentication.
  evidence:
  - status: 200
    url: https://app.us.fountainlife.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-02'
description: Fountain Life offers an advanced longevity and healthspan membership platform that leverages AI‑guided diagnostics and restorative therapeutics. The service aims to detect life‑threatening diseases early, boost energy, sharpen memory, and extend healthspan. Recognized as Longevity Clinic of the Year 2025, it provides personalized health insights, preventive care, and cutting‑edge treatments to help members achieve longer, healthier lives.
image: https://cdn.prod.website-files.com/655b9a852f3d2a5de3c90048/69740893bbd115b1a317a627_Fountain%20Life%20-%20OG%20Image.png
layout: provider
modified: '2026-12-02'
name: Fountainlife
nav: Providers
network: true
overview: 'Fountainlife is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Longevity, Health Tech, Artificial Intelligence, and Membership.


  Fountainlife''s developer surface includes support, signup flow, engineering blog, and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 14.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.9
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fountainlife/fountainlife-2026-12-08T210613.png
security:
- kind: domain-security
  name: Fountainlife Domain Security
  slug: fountainlife-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fountainlife
tags:
- Company
- Longevity
- Health Tech
- Artificial Intelligence
- Membership
website: https://fountainlife.com
---
