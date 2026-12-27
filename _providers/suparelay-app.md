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
- group: other
  href: https://artifacts.apis.io/suparelay-app/hosts/suparelay-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suparelay-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/suparelay-app/vendors/suparelay-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suparelay-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://suparelay.app/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alexander-zuev
- group: auth
  href: https://artifacts.apis.io/suparelay-app/security/suparelay-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suparelay-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suparelay.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suparelay.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suparelay.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://suparelay.app/support
- group: docs
  title: ''
  type: Documentation
  url: https://suparelay.app/ai
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.suparelay.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Suparelay provides a web-based service that lets users make phone calls from their computer or browser without installing software. It offers international calling at low per‑minute rates, supports credit‑based payments, and includes tools such as mic testing, audio conversion, and noise generation. The platform also integrates AI assistants and offers a desktop app, aiming to simplify voice communication for personal and business use.
image: https://suparelay.app/brand/og-image.png
layout: provider
modified: '2026-11-26'
name: Suparelay
nav: Providers
network: true
overview: 'Suparelay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, VoIP, International Calling, AI Integration, and Web App.


  Suparelay''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    base: 13.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Suparelay Domain Security
  slug: suparelay-app-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: suparelay-app
tags:
- Telecommunications
- VoIP
- International Calling
- AI Integration
- Web App
website: https://suparelay.app/
---
