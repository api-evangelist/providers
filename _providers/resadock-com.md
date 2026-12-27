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
api_count: 1
apis:
- description: Booking API for local French service professionals, documented at https://resadock.com/docs
  name: Resadock API
  slug: resadock-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/resadock-com/conformance/resadock-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resadock-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resadock-com/llms/resadock-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resadock-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/resadock-com/well-known/resadock-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resadock-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/resadock-com/hosts/resadock-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resadock-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resadock.com/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resadock.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://resadock.com/docs
- group: auth
  href: https://artifacts.apis.io/resadock-com/security/resadock-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resadock-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resadock.com/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are HTML shells requiring JavaScript to view full API details.
  evidence:
  - status: 200
    url: https://resadock.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Resadock provides a booking rail that connects AI agents such as Claude and ChatGPT with local French service professionals. It offers a multi‑tenant MCP server where agents can search, quote, and reserve appointments, with professional confirmation via a simple thumb‑up. The platform is GDPR‑compliant, commission‑free for professionals, and supports test keys for sandbox integration.
layout: provider
modified: '2026-11-23'
name: Resadock
nav: Providers
network: true
overview: 'Resadock is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Booking, Artificial Intelligence, MCP, French, and Software-as-a-Service.


  Resadock''s developer surface includes documentation and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 13.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resadock Domain Security
  slug: resadock-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: resadock-com
tags:
- Booking
- Artificial Intelligence
- MCP
- French
- Software-as-a-Service
website: https://resadock.com/
---
