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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cobbery/well-known/cobbery-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cobbery-well-known.yml
- group: other
  href: https://artifacts.apis.io/cobbery/hosts/cobbery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cobbery-hosts.yml
- group: other
  href: https://artifacts.apis.io/cobbery/vendors/cobbery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cobbery-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cobbery.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cobbery.com/privacy
- group: auth
  href: https://artifacts.apis.io/cobbery/security/cobbery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cobbery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cobbery.com
coverage:
  checked: '2026-12-14'
  detail: Trust center page renders only via JavaScript, no machine‑readable API spec found.
  evidence:
  - status: 200
    url: https://trust.cobbery.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Cobbery provides an AI‑powered litigation platform that helps legal teams discover, collect, analyze and produce case data across the full spectrum of litigation. Their Discovery platform enables fast searching of large document collections, while forensic‑collection services gather phones and computers. The Appeal suite offers AI‑driven mock oral arguments and strategic insights. Cobbery’s technology aims to give counsel an edge from intake through appeal, accelerating case preparation and reducing costs.
image: https://cobbery.com/opengraph.png
layout: provider
modified: '2026-12-14'
name: Cobbery
nav: Providers
network: true
overview: Cobbery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Litigation, Discovery, Artificial Intelligence, Forensic collection, and Security.
random_paper: 22
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cobbery Domain Security
  slug: cobbery-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cobbery
tags:
- Litigation
- Discovery
- Artificial Intelligence
- Forensic collection
- Security
website: https://cobbery.com
---
