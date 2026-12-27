---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/wondder/plans/wondder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wondder-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wondder/llms/wondder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wondder-llms.txt
- group: other
  href: https://artifacts.apis.io/wondder/hosts/wondder-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wondder-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.wondder.io/
- group: auth
  href: https://artifacts.apis.io/wondder/security/wondder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wondder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wondder.io/en/
- group: company
  title: ''
  type: Blog
  url: https://wondder.io/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://wondder.io/en/contact/
- group: start
  title: ''
  type: SignUp
  url: https://wondder.io/en/free-demo/
- group: commercial
  title: ''
  type: Pricing
  url: https://wondder.io/en/packages/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wondder.io/en/privacy/
- group: other
  title: ''
  type: Imprint
  url: https://wondder.io/en/imprint/
- group: auth
  title: ''
  type: TrustCenter
  url: https://wondder.io/en/trust-centre/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wondder/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wondder
created: '2026-12-25'
description: wondder (operated by VaRc GmbH, Berlin) builds immersive virtual reality training for diversity, equity and inclusion in the workplace. Wearing a VR headset, employees live a working day from another person's point of view, facing gender, racial, disability or age bias, and then practise the conversations that follow in moderated debriefs and practice modules. It sells events, workshops and longer programmes to HR, L&D and people teams in companies and the public sector, priced by individual quote. The company publishes no public developer API.
image: https://wondder.io/img/og/default.de.jpg
layout: provider
modified: '2026-12-25'
name: wondder
nav: Providers
network: true
overview: 'wondder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Diversity and Inclusion, Corporate Training, and Human Resources.


  wondder''s developer surface includes documentation, engineering blog, support, signup flow, pricing, and 10 more developer resources.'
plans:
- name: wondder Plans Pricing
  plan_count: 3
  slug: wondder-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 18.8
      score: 11.7
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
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
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: wondder Domain Security
  slug: wondder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wondder
tags:
- Company
- Virtual Reality
- Diversity and Inclusion
- Corporate Training
- Human Resources
- Learning and Development
- Berlin
website: https://wondder.io/en/
---
