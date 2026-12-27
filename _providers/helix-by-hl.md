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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Helix by HL platform
  name: Helix API
  slug: helix-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/helix-by-hl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/helix-by-hl/hosts/helix-by-hl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helix-by-hl-hosts.yml
- group: other
  href: https://artifacts.apis.io/helix-by-hl/vendors/helix-by-hl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helix-by-hl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tifin.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tifin.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://tifin.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://tifin.com/product/tifinai/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://tifin.com/product/helix/get-started/
- group: auth
  href: https://artifacts.apis.io/helix-by-hl/security/helix-by-hl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helix-by-hl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tifin.com/product/helix/
coverage:
  checked: '2026-12-03'
  detail: Helix by HL provides documentation but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://tifin.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Helix by HL, part of TIFIN, offers an AI co‑pilot platform for private markets, helping wealth advisors and enterprises discover, evaluate, and implement private market funds. The solution simplifies fund discovery, provides detailed evaluation tools, and streamlines product implementation, aiming to increase confidence and efficiency in navigating alternative investments.
image: https://tifin.com/wp-content/uploads/Helix-home-hero.png
layout: provider
modified: '2026-12-03'
name: Helix by HL
nav: Providers
network: true
overview: 'Helix by HL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Wealth Management, Artificial Intelligence, Private Markets, and Investment Tools.


  Helix by HL''s developer surface includes getting-started guide and 9 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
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
    developer_ergonomics: 17.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
    skills: unknown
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
screenshot: https://apis.io/screenshots/helix-by-hl/helix-by-hl-2026-12-08T214236.png
security:
- kind: domain-security
  name: Helix by HL Domain Security
  slug: helix-by-hl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helix-by-hl
tags:
- Fintech
- Wealth Management
- Artificial Intelligence
- Private Markets
- Investment Tools
- Company
website: https://tifin.com/product/helix/
---
