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
  href: https://artifacts.apis.io/aleph-lab/hosts/aleph-lab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aleph-lab-hosts.yml
- group: other
  href: https://artifacts.apis.io/aleph-lab/vendors/aleph-lab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aleph-lab-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.alephlab.ai/
- group: auth
  href: https://artifacts.apis.io/aleph-lab/security/aleph-lab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aleph-lab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alephlab.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://alephlab.ai/guide?lang=en
- group: start
  title: ''
  type: Login
  url: https://alephlab.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alephlab.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alephlab.ai/privacy
created: '2026-12-09'
description: Aleph Lab, Inc. (a Delaware corporation, Y Combinator-backed, founded by Seoul National University and KAIST alumni) builds Aleph Kids, an AI-powered language-learning companion for children. Its AI character Annie joins kids inside games they already play, such as Minecraft on a private server, and holds spoken English conversations with them, correcting grammar in real time and providing transcripts for beginners. Aleph Kids is offered on the web (alephlab.ai, in English and Korean) and as iOS and Android apps. No public developer API, documentation or developer portal was found on the company's site.
image: https://alephlab.ai/images/og-en.jpg
layout: provider
modified: '2026-12-09'
name: Aleph Lab
nav: Providers
network: true
overview: 'Aleph Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, Language Learning, and Kids.


  Aleph Lab''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Aleph Lab Plans Pricing
  plan_count: 0
  slug: aleph-lab-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Aleph Lab Rate Limits
  slug: aleph-lab-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 18.4
      score: 9.5
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aleph Lab Domain Security
  slug: aleph-lab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aleph-lab
tags:
- Company
- Artificial Intelligence
- Education
- Language Learning
- Kids
- Gaming
- Minecraft
- Consumer App
website: https://alephlab.ai/
---
