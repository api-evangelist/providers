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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/getboothiq-com/plans/getboothiq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getboothiq-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getboothiq-com/llms/getboothiq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getboothiq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getboothiq-com/well-known/getboothiq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getboothiq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getboothiq-com/hosts/getboothiq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getboothiq-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getboothiq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getboothiq.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://getboothiq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://getboothiq.com/blog
- group: auth
  href: https://artifacts.apis.io/getboothiq-com/security/getboothiq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getboothiq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getboothiq.com/
coverage:
  checked: '2026-11-09'
  detail: No machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found after probing standard spec endpoints on the API host.
  evidence:
  - status: 0
    url: https://api.getboothiq.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: BoothIQ provides an AI‑powered lead capture application for trade shows and other in‑person events. The app lets exhibitors, attendees, and organizers scan badges or business cards, enrich contacts, and generate AI‑driven follow‑up emails and event insights without hardware rentals or per‑scan fees. It integrates with CRM systems on its Enterprise plan and works offline, syncing data when a connection is available.
image: https://getboothiq.com/images/open_graph_image.png
layout: provider
modified: '2026-11-09'
name: BoothIQ
nav: Providers
network: true
overview: 'BoothIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Lead Capture, Trade Shows, Artificial Intelligence, CRM Integration, and Offline Capture.


  BoothIQ''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: BoothIQ Plans Pricing
  plan_count: 4
  slug: getboothiq-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getboothiq-com/getboothiq-com-2026-12-08T212003.png
security:
- kind: domain-security
  name: BoothIQ Domain Security
  slug: getboothiq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getboothiq-com
tags:
- Lead Capture
- Trade Shows
- Artificial Intelligence
- CRM Integration
- Offline Capture
website: https://getboothiq.com/
---
