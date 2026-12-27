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
  href: https://artifacts.apis.io/grubel/vendors/grubel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grubel-vendors.yml
- group: other
  href: https://artifacts.apis.io/grubel/hosts/grubel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grubel-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.ashbyhq.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ashbyhq.com/
- group: auth
  href: https://artifacts.apis.io/grubel/security/grubel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grubel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grubel.ai
- group: company
  title: ''
  type: Blog
  url: https://grubel.ai/notes/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grubel.ai/privacy.html
- group: commercial
  title: ''
  type: Legal
  url: https://grubel.ai/imprint.html
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/grubel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/grubel
- group: other
  title: ''
  type: X
  url: https://x.com/grubelai
- group: other
  title: ''
  type: Email
  url: mailto:hello@grubel.ai
created: '2026-12-16'
description: grubel (Grubel GmbH, Berlin-registered with offices in Munich, a subsidiary of the Delaware corporation Grubel, Inc.) is a research lab that automates the AI specialization loop for legal work, so that every legal matter builds its own AI. Its system combines a data engine that curates task-relevant data and feedback, matter adaptation that specializes model, agent and harness to the matter at test time, and continual evaluation. It was founded by Moritz Hardt and Reinhard Heckel and is backed by Point Nine. The company offers early access by request and publishes no public API or developer documentation.
image: https://grubel.ai/og-image.png
layout: provider
modified: '2026-12-16'
name: grubel
nav: Providers
network: true
overview: 'grubel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal Tech, Machine Learning, and Research Lab.


  grubel''s developer surface includes getting-started guide, documentation, engineering blog, legal docs, and 9 more developer resources.'
plans:
- name: grubel Plans Pricing
  plan_count: 0
  slug: grubel-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: grubel Rate Limits
  slug: grubel-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 15.1
      score: 4.7
      weight: 0.15
    base: 11.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: grubel Domain Security
  slug: grubel-domain-security
  summary_line: TLSv1.3 · HSTS
slug: grubel
tags:
- Company
- Artificial Intelligence
- Legal Tech
- Machine Learning
- Research Lab
- Model Specialization
website: https://grubel.ai
---
