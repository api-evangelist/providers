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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dognote-app/well-known/dognote-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dognote-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/dognote-app/hosts/dognote-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dognote-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/dognote-app/vendors/dognote-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dognote-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.dognote.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.dognote.app/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rrebase
- group: docs
  title: ''
  type: Documentation
  url: https://help.dognote.app/
- group: auth
  href: https://artifacts.apis.io/dognote-app/security/dognote-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dognote-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dognote.app/
coverage:
  checked: '2026-11-05'
  detail: Documentation is served as a JavaScript-rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://help.dognote.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-05'
description: DogNote is a pet journal mobile application for iOS and Android that helps owners log events, care activities, and important information about their dogs and cats. The app consolidates pet health records, vaccination dates, feeding schedules, and daily activities into a single digital journal, providing reminders and insights to improve pet care.
image: https://dognote.app/page-preview.png
layout: provider
modified: '2026-11-05'
name: DogNote
nav: Providers
network: true
overview: 'DogNote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pets, Mobile App, Journals, Health, and Dog Note.


  DogNote''s developer surface includes documentation and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 10.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DogNote Domain Security
  slug: dognote-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dognote-app
tags:
- Pets
- Mobile App
- Journals
- Health
- Dog Note
website: https://dognote.app/
---
