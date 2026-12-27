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
api_count: 0
artifact_total: 1
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lexeotx.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lexeotx.com/privacy-notice/
- group: other
  title: ''
  type: Leadership
  url: https://www.lexeotx.com/team/
- group: other
  href: https://artifacts.apis.io/lexeo-therapeutics/hosts/lexeo-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lexeo-therapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lexeo-therapeutics/security/lexeo-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexeo-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lexeotx.com
coverage:
  checked: '2026-12-18'
  detail: Lexeo Therapeutics is a biotech company with no public API offering.
  evidence:
  - status: 200
    url: https://www.lexeotx.com
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: Lexeo Therapeutics is a biotechnology company focused on developing innovative therapies for rare diseases. The company leverages advanced molecular platforms to discover and advance therapeutic candidates, aiming to address unmet medical needs. While detailed public information is limited, Lexeo positions itself within the biotech sector, emphasizing research-driven drug development and collaboration with academic and industry partners.
image: https://www.lexeotx.com/wp-content/themes/lexeo/assets/img/favicon/apple-touch-icon.png
layout: provider
modified: '2026-12-05'
name: Lexeo Therapeutics
nav: Providers
network: true
overview: Lexeo Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Therapeutics, Rare Disease, Drug Development, and Research.
random_paper: 3
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexeo-therapeutics/lexeo-therapeutics-2026-12-08T224519.png
security:
- kind: domain-security
  name: Lexeo Therapeutics Domain Security
  slug: lexeo-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lexeo-therapeutics
tags:
- Biotechnology
- Therapeutics
- Rare Disease
- Drug Development
- Research
website: https://www.lexeotx.com
---
