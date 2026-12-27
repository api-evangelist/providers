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
- description: Public API reference not found; the provider's website offers documentation but no machine‑readable contract.
  name: Pok Pok API
  slug: pok-pok-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pok-pok/hosts/pok-pok-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pok-pok-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://playpokpok.com/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PlayPokPok
- group: auth
  href: https://artifacts.apis.io/pok-pok/security/pok-pok-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pok-pok-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playpokpok.com
- group: company
  title: ''
  type: Blog
  url: https://playpokpok.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playpokpok.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playpokpok.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://playpokpok.com/contact-us/
coverage:
  checked: '2026-12-17'
  detail: Website pages are rendered via JavaScript and no machine‑readable API spec is available.
  evidence:
  - status: 200
    url: https://playpokpok.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Pok Pok is a low‑stimulation educational app for children aged 2‑7, offering Montessori‑inspired digital toys that provide a calmer, screen‑time learning experience. The award‑winning app combines creative play with early learning concepts, helping toddlers develop skills through interactive, low‑distraction games. It is available on iOS and focuses on safe, engaging content for young learners.
image: https://playpokpok.com/res/previews/home.jpg
layout: provider
modified: '2026-12-17'
name: Pok Pok
nav: Providers
network: true
overview: 'Pok Pok is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Mobile App, Kids, Montessori, and Parenting.


  Pok Pok''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 11.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.83
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pok Pok Domain Security
  slug: pok-pok-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pok-pok
tags:
- Education
- Mobile App
- Kids
- Montessori
- Parenting
website: https://playpokpok.com
---
