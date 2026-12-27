---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/getsharepa-ch/plans/getsharepa-ch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getsharepa-ch-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getsharepa-ch/well-known/getsharepa-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsharepa-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsharepa-ch/hosts/getsharepa-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsharepa-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsharepa-ch/vendors/getsharepa-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsharepa-ch-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://getsharepa.ch/en/guides
- group: auth
  href: https://artifacts.apis.io/getsharepa-ch/security/getsharepa-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsharepa-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsharepa.ch/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://app.getsharepa.ch/mcp
  - status: 200
    url: https://getsharepa.ch/
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: Sharepa provides a no‑code AI‑powered website builder that lets users create and publish landing pages directly from chat prompts. The platform supports multiple languages, offers free publishing for up to three pages, and includes features like password protection, custom domains, and analytics. It integrates with popular AI models such as Claude, ChatGPT, Gemini, and others, targeting creators, small businesses, and developers looking for rapid web deployment without coding.
image: https://getsharepa.ch/og.png?v=058
layout: provider
modified: '2026-11-10'
name: sharepa
nav: Providers
network: true
overview: 'sharepa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, No-Code, Website Builder, ChatGPT, and Sharepa.


  sharepa''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: sharepa Plans Pricing
  plan_count: 1
  slug: getsharepa-ch-plans-pricing
random_paper: 28
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 10.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getsharepa-ch/getsharepa-ch-2026-12-08T212205.png
security:
- kind: domain-security
  name: sharepa Domain Security
  slug: getsharepa-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getsharepa-ch
tags:
- Artificial Intelligence
- No-Code
- Website Builder
- ChatGPT
- Sharepa
website: https://getsharepa.ch/
---
