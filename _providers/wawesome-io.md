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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Wawesome Io Webhooks
  slug: wawesome-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/wawesome-io/plans/wawesome-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wawesome-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wawesome-io/asyncapi/wawesome-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wawesome-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/wawesome-io/cli/wawesome-io-cli.yml
  title: ''
  type: CLI
  url: cli/wawesome-io-cli.yml
- group: agent
  href: https://artifacts.apis.io/wawesome-io/llms/wawesome-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wawesome-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/wawesome-io/well-known/wawesome-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wawesome-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/wawesome-io/hosts/wawesome-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wawesome-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wawesome-io/vendors/wawesome-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wawesome-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.wawesome.io</code
- group: auth
  href: https://artifacts.apis.io/wawesome-io/security/wawesome-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wawesome-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wawesome.io/
- group: docs
  title: ''
  type: Documentation
  url: https://wawesome.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://wawesome.io/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://wawesome.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wawesome.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wawesome.io/legal/terms-of-service
- group: operate
  title: ''
  type: ChangeLog
  url: https://wawesome.io/changelog
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s API host.
  evidence:
  - status: 404
    url: https://api.wawesome.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Wawesome provides a platform for freelancers and studios to host client sites with fixed‑price plans, no usage meters, and guaranteed uptime. It offers ready‑made templates, easy deployment via CLI, and built‑in monitoring. The service emphasizes transparent billing, automatic scaling during busy months, and a simple dashboard for managing apps, functions, and schedules.
image: https://wawesome.io/og.png
layout: provider
modified: '2026-11-28'
name: wawesome
nav: Providers
network: true
overview: 'wawesome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Freelancers, Templates, Fixed Price, and Monitoring.


  The wawesome catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  wawesome''s developer surface includes CLI, documentation, getting-started guide, pricing, changelog, and 11 more developer resources.'
plans:
- name: wawesome Plans Pricing
  plan_count: 4
  slug: wawesome-io-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 35.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: wawesome Domain Security
  slug: wawesome-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wawesome-io
tags:
- Hosting
- Freelancers
- Templates
- Fixed Price
- Monitoring
website: https://wawesome.io/
---
