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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Kensaurus services as described on the website.
  name: Kensaurus API
  slug: kensaurus
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kensaur-us/llms/kensaur-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kensaur-us-llms.txt
- group: auth
  href: https://artifacts.apis.io/kensaur-us/well-known/kensaur-us-tsumagoi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kensaur-us-tsumagoi-security.txt
- group: agent
  href: https://artifacts.apis.io/kensaur-us/well-known/kensaur-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kensaur-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/kensaur-us/hosts/kensaur-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kensaur-us-hosts.yml
- group: other
  href: https://artifacts.apis.io/kensaur-us/vendors/kensaur-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kensaur-us-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kensaur.us/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://kensaur.us/press/
- group: auth
  href: https://artifacts.apis.io/kensaur-us/security/kensaur-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kensaur-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kensaur.us/
- group: company
  title: ''
  type: Blog
  url: https://kensaur.us/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kensaurus
- group: commercial
  title: ''
  type: Pricing
  url: https://kensaur.us/pricing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kensaurus/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kensaurus/mushi-mushi
coverage:
  checked: '2026-11-13'
  detail: The provider's website offers no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://kensaur.us/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kensaurus LLC is a Tokyo‑based studio that builds software, mobile and web apps, IoT systems, 3D experiences, and AI tools. Founded in 2025, it operates in multiple languages and runs projects like the Tsumagoi Work&Camp mountain lounge, Mushi Mushi bug‑reporting widget, Solo Boss accounting assistant, and various AI‑powered utilities.
image: https://kensaur.us/og-image.jpg
layout: provider
modified: '2026-11-13'
name: Kensaurus LLC
nav: Providers
network: true
overview: 'Kensaurus LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software Development, Mobile App, Web App, IoT, and AI Tools.


  Kensaurus LLC''s developer surface includes engineering blog, pricing, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 14.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.45
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 8.6
    discoverability: 76.8
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kensaur-us/kensaur-us-2026-12-08T222625.png
security:
- kind: domain-security
  name: Kensaurus LLC Domain Security
  slug: kensaur-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kensaur-us
tags:
- Software Development
- Mobile App
- Web App
- IoT
- AI Tools
- Accounting
website: https://kensaur.us/
---
