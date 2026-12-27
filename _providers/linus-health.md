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
- group: design
  href: https://artifacts.apis.io/linus-health/conformance/linus-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linus-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/linus-health/hosts/linus-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linus-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/linus-health/vendors/linus-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linus-health-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://linushealth.com/about/news
- group: start
  title: ''
  type: Login
  url: https://linushealth.com/login
- group: other
  title: ''
  type: Leadership
  url: https://linushealth.com/about/team
- group: auth
  href: https://artifacts.apis.io/linus-health/security/linus-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linus-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linushealth.com:443/?redirect=true&
- group: company
  title: ''
  type: Blog
  url: https://linushealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linushealth.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linushealth.com/en/terms-of-use
coverage:
  checked: '2026-12-06'
  detail: All API endpoints return 403 or require authentication; no public spec is available.
  evidence:
  - status: 200
    url: https://trust.linushealth.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-05'
description: Linus Health provides a science‑driven platform for early detection and monitoring of cognitive health. Their digital assessments, including the Cognitive Change Engine (CCE), enable clinicians and researchers to capture process‑based metrics, support clinical trials, and improve patient outcomes through personalized, data‑rich insights. The company focuses on brain health, dementia detection, and cognitive care across medical practices, health systems, and life‑science partners.
image: https://linushealth.com/hubfs/Photography%20-%20NEW%20BRAND/Man%20leaning%20forward.png
layout: provider
modified: '2026-12-05'
name: Linus Health
nav: Providers
network: true
overview: 'Linus Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Cognitive, Brain, Diagnostics, and Artificial Intelligence.


  Linus Health''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linus-health/linus-health-2026-12-08T224851.png
security:
- kind: domain-security
  name: Linus Health Domain Security
  slug: linus-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linus-health
tags:
- Health
- Cognitive
- Brain
- Diagnostics
- Artificial Intelligence
website: https://linushealth.com:443/?redirect=true&
---
