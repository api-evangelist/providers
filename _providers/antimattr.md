---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/antimattr/vendors/antimattr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/antimattr-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/antimattr/plans/antimattr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/antimattr-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/antimattr/hosts/antimattr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/antimattr-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.antimattr.one/
- group: auth
  href: https://artifacts.apis.io/antimattr/security/antimattr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antimattr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.antimattr.one/
- group: other
  title: ''
  type: Product
  url: https://www.antimattr.one/project-mnemosyne
- group: company
  title: ''
  type: Blog
  url: https://www.antimattr.one/essays
- group: operate
  title: ''
  type: Contact
  url: https://www.antimattr.one/contact
- group: start
  title: ''
  type: Login
  url: https://app.antimattr.one/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.antimattr.one/tnc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.antimattr.one/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/antimattr/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/antimattr_one
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/antimattr
created: '2026-12-09'
description: antimattr (legal entity Antimattr Private Limited) is a Y Combinator Fall 2026 startup building voice-first hardware for human-agent interaction. Its first product, Project Mnemosyne, is an interface purpose-built for memory and voice productivity, letting users work with their voice and stay on top of their AI agents, designed to work in noisy environments and announced to unveil in Q4 2026 with early-access reservations open. The company also names future projects (Soteria, Athena) and runs a companion web app; it does not publish a public developer API or documentation.
image: https://framerusercontent.com/assets/suPJjMkwSBzAMHhPBIVsuhczz8.png
layout: provider
modified: '2026-12-09'
name: antimattr
nav: Providers
network: true
overview: 'antimattr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Voice Interfaces, AI Agents, and Wearables.


  antimattr''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: antimattr Plans Pricing
  plan_count: 4
  slug: antimattr-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: antimattr Domain Security
  slug: antimattr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: antimattr
tags:
- Company
- Hardware
- Voice Interfaces
- AI Agents
- Wearables
- Productivity
- Y Combinator
website: https://www.antimattr.one/
---
