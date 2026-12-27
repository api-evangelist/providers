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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/alkali/hosts/alkali-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alkali-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alkali.engineering/
- group: auth
  href: https://artifacts.apis.io/alkali/security/alkali-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alkali-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alkali.engineering/
- group: docs
  title: ''
  type: Documentation
  url: https://www.alkali.engineering/docs
- group: company
  title: ''
  type: Blog
  url: https://www.alkali.engineering/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Alkali-Sim
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alkali-engineering/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alkali.engineering/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alkali.engineering/privacy
created: '2026-12-09'
description: Alkali (Alkali Engineering, Inc.) is a Y Combinator-backed company building AI steel takeoff software for structural steel fabricators and erectors. Its web application reads construction drawing PDFs and uses AI to detect beams, columns, joists, braces and base plates, calculates tonnage with built-in AISC weights, produces stock-aware nesting plans and a live 3D estimate model with bill of materials, and exports material lists to Tekla, Bluebeam, Adobe and Excel. No public developer API is documented on its site.
image: https://www.alkali.engineering/public_landing.png
layout: provider
modified: '2026-12-09'
name: Alkali
nav: Providers
network: true
overview: 'Alkali is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Steel Estimation, Takeoff, and Artificial Intelligence.


  Alkali''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Alkali Plans Pricing
  plan_count: 0
  slug: alkali-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Alkali Rate Limits
  slug: alkali-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 13.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alkali Domain Security
  slug: alkali-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alkali
tags:
- Company
- Construction
- Steel Estimation
- Takeoff
- Artificial Intelligence
- Structural Engineering
- Fabrication
website: https://www.alkali.engineering/
---
