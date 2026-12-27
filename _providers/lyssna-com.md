---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/lyssna-com/plans/lyssna-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lyssna-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lyssna-com/llms/lyssna-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyssna-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lyssna-com/well-known/lyssna-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lyssna-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/lyssna-com/well-known/lyssna-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lyssna-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lyssna-com/hosts/lyssna-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lyssna-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lyssna-com/vendors/lyssna-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lyssna-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.lyssna.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lyssna.com/
- group: auth
  title: ''
  type: Security
  url: https://app.lyssna.com/security
- group: auth
  href: https://artifacts.apis.io/lyssna-com/security/lyssna-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyssna-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lyssna.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lyssna.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lyssna.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.lyssna.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.lyssna.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lyssna.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lyssna.com/privacy
created: '2026-11-17'
description: Lyssna provides a user research and usability testing platform that enables companies to conduct card sorting, first click, five‑second, live website, mobile, preference, prototype testing, recordings, surveys, tree testing, user interviews, and more. It offers a research panel calculator, AI‑powered research tools, and integrations for comprehensive market research, concept testing, and enterprise UX, helping marketers, product designers, managers, and researchers gather actionable insights.
image: https://www.lyssna.com/opengraph.png?title=User+Research+%26+Usability+Testing+Platform
layout: provider
modified: '2026-11-17'
name: Lyssna
nav: Providers
network: true
overview: 'Lyssna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include User Research, Usability Testing, Market Research, UX Design, and Software-as-a-Service.


  Lyssna''s developer surface includes documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Lyssna Plans Pricing
  plan_count: 3
  slug: lyssna-com-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 24.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lyssna-com/lyssna-com-2026-12-08T225636.png
security:
- kind: domain-security
  name: Lyssna Domain Security
  slug: lyssna-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lyssna-com
tags:
- User Research
- Usability Testing
- Market Research
- UX Design
- Software-as-a-Service
website: https://lyssna.com/
---
