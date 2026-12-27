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
- description: Superpower provides a health super‑app with biomarker testing and personalized health protocols.
  name: Superpower API
  slug: superpower-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/superpower/conformance/superpower-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superpower-conformance.yml
- group: other
  href: https://artifacts.apis.io/superpower/hosts/superpower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superpower-hosts.yml
- group: other
  href: https://artifacts.apis.io/superpower/vendors/superpower-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superpower-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superpower.com/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.superpower.com/register
- group: operate
  title: ''
  type: Roadmap
  url: https://superpower.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superpower.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://superpower.com/locations/pennsylvania/media
- group: other
  title: ''
  type: Leadership
  url: https://superpower.com/blog-categories/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://superpower.com/blog-categories/changelog
- group: company
  title: ''
  type: Blog
  url: https://superpower.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superpower.com/
- group: auth
  href: https://artifacts.apis.io/superpower/security/superpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superpower.com
coverage:
  checked: '2026-12-18'
  detail: Docs site redirects to a login page, preventing access to API documentation.
  evidence:
  - status: 302
    url: https://docs.superpower.com
  reason: auth-required
  state: gated
created: '2026-12-18'
description: Superpower provides a health super‑app that offers comprehensive biomarker testing, peptide therapies, and personalized health protocols. By analyzing over 100 biomarkers across hormones, thyroid, genetics and more, it delivers actionable insights and customized treatment plans, aiming to prevent disease and enhance human performance.
image: https://cdn.prod.website-files.com/63792ff4f3d6aa3d62071b61/69dee1b70c6f9c87bea4d2c9_Home.png
layout: provider
modified: '2026-12-18'
name: Superpower
nav: Providers
network: true
overview: 'Superpower is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Biomarkers, Personalized Medicine, Wellness, and Company.


  Superpower''s developer surface includes signup flow, changelog, engineering blog, documentation, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 19.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Superpower Domain Security
  slug: superpower-domain-security
  summary_line: TLSv1.3 · DMARC
slug: superpower
tags:
- Health
- Biomarkers
- Personalized Medicine
- Wellness
- Company
website: https://superpower.com
---
