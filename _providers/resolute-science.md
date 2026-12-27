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
- description: API documentation for Resolute Science's platform, referenced from the releases page.
  name: Resolute Science API
  slug: resolute-science-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/resolute-science/hosts/resolute-science-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/resolute-science-hosts.yml
- group: other
  href: https://artifacts.apis.io/resolute-science/vendors/resolute-science-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/resolute-science-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resolutescience.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resolutescience.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://resolutescience.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://resolutescience.com/team/
- group: operate
  title: ''
  type: ChangeLog
  url: https://resolutescience.com/releases/
- group: auth
  href: https://artifacts.apis.io/resolute-science/security/resolute-science-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resolute-science-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resolutescience.com/
created: '2026-12-20'
description: Resolute Science is a San Diego‑based biotech company advancing a pipeline of first‑in‑class, chemically synthesized polymer‑drug conjugates for the treatment of solid tumors. The company focuses on targeting tumor‑associated macrophages (TAMs) to deliver cytotoxic or radiotherapeutic payloads deep into solid tumors, aiming to overcome resistance mechanisms in aggressive cancers. Their platform seeks to provide novel therapeutic options for patients with limited treatment choices, leveraging innovative chemistry and biology to improve outcomes.
image: https://resolutescience.com/wp-content/uploads/2026/10/AIM-HI-2026-Winner-Badge-v2.png
layout: provider
modified: '2026-12-20'
name: Resolute Science
nav: Providers
network: true
overview: 'Resolute Science is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cancer Therapeutics, Drug Development, Biopharma, and San Diego.


  Resolute Science''s developer surface includes changelog and 8 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resolute Science Domain Security
  slug: resolute-science-domain-security
  summary_line: TLSv1.3
slug: resolute-science
tags:
- Biotechnology
- Cancer Therapeutics
- Drug Development
- Biopharma
- San Diego
website: https://resolutescience.com/
---
