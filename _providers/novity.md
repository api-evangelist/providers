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
- description: Novity provides a developer portal at https://portal.novity.io/ but its pages are rendered via JavaScript and no machine‑readable API specifications were found.
  name: Novity Developer Portal
  slug: novity-developer-portal
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/novity/hosts/novity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novity-hosts.yml
- group: other
  href: https://artifacts.apis.io/novity/vendors/novity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novity-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novity.io/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novity.io/en/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://novity.io/en/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.novity.io/
- group: company
  title: ''
  type: Blog
  url: https://novity.io/blog
- group: auth
  href: https://artifacts.apis.io/novity/security/novity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novity.io/
created: '2026-12-17'
description: Novity is a technology partner specializing in software engineering and AI solutions. Based in Madagascar with a presence in Paris, Novity offers consulting, development, data, AI, and security services to European startups and enterprises. Their team of over 120 experts delivers end‑to‑end digital transformation, from architecture audits to AI model deployment, ensuring robust, scalable, and secure software products.
layout: provider
modified: '2026-12-17'
name: Novity
nav: Providers
network: true
overview: 'Novity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software Engineering, AI Engineering, Tech Consulting, Product Management, and Security Architecture.


  Novity''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - madagascar
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novity Domain Security
  slug: novity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: novity
tags:
- Software Engineering
- AI Engineering
- Tech Consulting
- Product Management
- Security Architecture
website: https://novity.io/
---
