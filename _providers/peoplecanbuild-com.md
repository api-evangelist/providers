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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 2.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: People Can Build Agentic Access
  operation_count: 2
  slug: peoplecanbuild-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Public API providing company profile, reference projects, and quote-request action for AI agents.
  name: Public Agent API
  slug: public-agent-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/peoplecanbuild-com/agentic-access/peoplecanbuild-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peoplecanbuild-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/peoplecanbuild-com/rules/peoplecanbuild-com-rules.yml
  title: ''
  type: Spectral
  url: rules/peoplecanbuild-com-rules.yml
- group: design
  href: https://artifacts.apis.io/peoplecanbuild-com/conformance/peoplecanbuild-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peoplecanbuild-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peoplecanbuild-com/llms/peoplecanbuild-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peoplecanbuild-com-llms.txt
- group: other
  href: https://artifacts.apis.io/peoplecanbuild-com/hosts/peoplecanbuild-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peoplecanbuild-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/peoplecanbuild-com/vendors/peoplecanbuild-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peoplecanbuild-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peoplecanbuild-com/security/peoplecanbuild-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peoplecanbuild-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peoplecanbuild.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.peoplecanbuild.com/
- group: company
  title: ''
  type: About
  url: https://www.peoplecanbuild.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.peoplecanbuild.com/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.peoplecanbuild.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peoplecanbuild.com/cookie-policy/
created: '2026-11-20'
description: People Can Build is a Poland‑based general contractor specializing in design, fabrication, logistics and on‑site assembly of exhibition stands for agencies across Europe, the Middle East, East Asia and the United States. With over 500 stands delivered in 16 years, they operate white‑label, offering fixed opening‑day guarantees, multilingual support and end‑to‑end project management for trade‑show clients. Their portfolio includes large‑scale pavilions such as GITEX Eur, serving a global client base while maintaining a lean core team in Poznań.
image: https://www.peoplecanbuild.com/_astro/og-image.BM1HMrJc.png
layout: provider
modified: '2026-11-20'
name: People Can Build
nav: Providers
network: true
overview: 'People Can Build is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Exhibition, White Label, Europe, and Trade Shows.


  The People Can Build catalog on APIs.io includes 1 Spectral governance ruleset.


  People Can Build''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: People Can Build API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: peoplecanbuild-com-rules
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: People Can Build Domain Security
  slug: peoplecanbuild-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peoplecanbuild-com
tags:
- Construction
- Exhibition
- White Label
- Europe
- Trade Shows
website: https://peoplecanbuild.com/
---
