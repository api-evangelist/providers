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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/futureclinic/llms/futureclinic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/futureclinic-llms.txt
- group: agent
  href: https://artifacts.apis.io/futureclinic/well-known/futureclinic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/futureclinic-well-known.yml
- group: other
  href: https://artifacts.apis.io/futureclinic/hosts/futureclinic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/futureclinic-hosts.yml
- group: other
  href: https://artifacts.apis.io/futureclinic/vendors/futureclinic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/futureclinic-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://futureclinic.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://futureclinic.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://futureclinic.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/futureclinic
- group: auth
  href: https://artifacts.apis.io/futureclinic/security/futureclinic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futureclinic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.futureclinic.com
coverage:
  checked: '2026-12-16'
  detail: No machine‑readable API contract was found on the provider's API host; attempts to fetch OpenAPI at known paths returned 404.
  evidence:
  - status: 404
    url: https://api.futureclinic.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: FutureClinic provides AI‑driven telehealth services, connecting patients with licensed doctors through a chat interface. Users can start a conversation, select a physician, and receive medical advice, prescriptions, and follow‑up care entirely online. The platform emphasizes privacy, secure messaging, and integration with health records, aiming to make accessible, convenient healthcare for a broad audience.
image: https://futureclinic.com/social-card.png
layout: provider
modified: '2026-12-16'
name: FutureClinic
nav: Providers
network: true
overview: 'FutureClinic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Artificial Intelligence, Healthcare, and Chat.


  FutureClinic''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FutureClinic Domain Security
  slug: futureclinic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: futureclinic
tags:
- Company
- Telehealth
- Artificial Intelligence
- Healthcare
- Chat
website: https://www.futureclinic.com
---
