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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/thecoop-media/hosts/thecoop-media-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thecoop-media-hosts.yml
- group: other
  href: https://artifacts.apis.io/thecoop-media/vendors/thecoop-media-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thecoop-media-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thecoop-media/security/thecoop-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecoop-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thecoop.media/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thecoop.media/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thecoop.media/terms
- group: operate
  title: ''
  type: Contact
  url: https://thecoop.media/about
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://thecoop.media/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: THE COOP is an independent journalism platform focused on the iGaming industry, providing in‑depth reporting, analysis, and data‑driven insights. It covers payments, platforms, technology, regulation, and market trends, aiming to inform operators, regulators, and stakeholders with unbiased, ad‑free content.
image: https://thecoop.media/og.png
layout: provider
modified: '2026-11-25'
name: THE COOP
nav: Providers
network: true
overview: THE COOP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Journalism, iGaming, Payments, Technology, and Research.
random_paper: 11
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.36
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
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
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: THE COOP Domain Security
  slug: thecoop-media-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thecoop-media
tags:
- Journalism
- iGaming
- Payments
- Technology
- Research
website: https://thecoop.media/
---
