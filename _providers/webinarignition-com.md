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
    event_surface_described: documented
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/webinarignition-com/llms/webinarignition-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webinarignition-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/webinarignition-com/well-known/webinarignition-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webinarignition-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/webinarignition-com/hosts/webinarignition-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webinarignition-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/webinarignition-com/vendors/webinarignition-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webinarignition-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://webinarignition.com/webhooks/
- group: auth
  href: https://artifacts.apis.io/webinarignition-com/security/webinarignition-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webinarignition-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webinarignition.com/
- group: company
  title: ''
  type: Blog
  url: https://webinarignition.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webinarignition.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webinarignition.com/privacy-policy-agreement/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing common spec endpoints on api.webinarignition.com.
  evidence:
  - status: 403
    url: https://api.webinarignition.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WebinarIgnition provides a WordPress plugin that enables live and evergreen webinars with built‑in sales funnels, AI‑generated content, and unlimited attendees. The platform offers a complete webinar system, including registration, automated webinars, interactive features, and integration with tools like Calendly and Mentimeter, all without per‑seat fees.
image: https://mcp.webinarignition.com/assets/wi-share-icon-xl-1200.png
layout: provider
modified: '2026-11-28'
name: WebinarIgnition
nav: Providers
network: true
overview: 'WebinarIgnition is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Webinar, WordPress, Live Webinar, Evergreen, and Artificial Intelligence.


  WebinarIgnition''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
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
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WebinarIgnition Domain Security
  slug: webinarignition-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: webinarignition-com
tags:
- Webinar
- WordPress
- Live Webinar
- Evergreen
- Artificial Intelligence
website: https://webinarignition.com/
---
