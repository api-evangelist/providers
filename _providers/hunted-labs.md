---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hunted-labs/plans/hunted-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hunted-labs-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hunted-labs/hosts/hunted-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hunted-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/hunted-labs/vendors/hunted-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hunted-labs-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.huntedlabs.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.huntedlabs.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.huntedlabs.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.huntedlabs.com/blog
- group: auth
  href: https://artifacts.apis.io/hunted-labs/security/hunted-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hunted-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.huntedlabs.com/
coverage:
  detail: Hunted Labs provides SaaS security products but does not publish a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.huntedlabs.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hunted Labs provides proactive security solutions focused on protecting software supply chains and open‑source dependencies. Their mission, “Protect the Hunted,” drives products like DepsDiver, DepsDiver Assist, Diver‑CLI, and Entercept, which help organizations detect hidden foreign influence in code, manage SBOMs, and secure containers. The company emphasizes honesty, integrity, vigilance, and commitment, offering threat reports, research, and consulting to safeguard clients against nation‑state and insider threats.
image: https://cdn.prod.website-files.com/696a90e256c3bf08d9bf0242/69dfa1aa4009ec7deac212c4_home.webp
layout: provider
modified: '2026-12-03'
name: Hunted Labs
nav: Providers
network: true
overview: 'Hunted Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software Supply Chain Security, Open Source Dependency Risk, Identity Attribution, CI/CD Security, and Threat Intelligence.


  Hunted Labs'' developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Hunted Labs Plans Pricing
  plan_count: 2
  slug: hunted-labs-plans-pricing
random_paper: 31
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hunted-labs/hunted-labs-2026-12-08T215456.png
security:
- kind: domain-security
  name: Hunted Labs Domain Security
  slug: hunted-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hunted-labs
tags:
- Software Supply Chain Security
- Open Source Dependency Risk
- Identity Attribution
- CI/CD Security
- Threat Intelligence
website: https://www.huntedlabs.com/
---
