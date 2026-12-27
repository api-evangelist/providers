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
- description: Practical guides for staying informed, beating information overload, and building a tech news routine.
  name: Guides
  slug: guides
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/yourtrace-online/well-known/yourtrace-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yourtrace-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/yourtrace-online/hosts/yourtrace-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yourtrace-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/yourtrace-online/vendors/yourtrace-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yourtrace-online-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.yourtrace.online/blog/category/guides
- group: auth
  href: https://artifacts.apis.io/yourtrace-online/security/yourtrace-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yourtrace-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.yourtrace.online/
- group: company
  title: ''
  type: Blog
  url: https://www.yourtrace.online/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yourtrace.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yourtrace.online/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.yourtrace.online/contact
- group: company
  title: ''
  type: About
  url: https://www.yourtrace.online/about
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite public documentation.
  evidence:
  - status: 200
    url: https://www.yourtrace.online/blog/category/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Trace provides a free daily digest of the most important technology and AI news, aggregating over 100 sources each morning. The service is built and run by developer Tarun Tomar, offering AI‑generated summaries, source links, and an open‑source codebase under AGPL. Users can subscribe to the email feed, browse the web feed, or use the Chrome extension. The platform is ad‑free, open source, and supported by optional sponsor slots.
image: https://www.yourtrace.online/opengraph-image?v=redesign-2026-10
layout: provider
modified: '2026-11-28'
name: Trace
nav: Providers
network: true
overview: 'Trace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include News, Artificial Intelligence, Technology, Open Source, and Free.


  Trace''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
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
  name: Trace Domain Security
  slug: yourtrace-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yourtrace-online
tags:
- News
- Artificial Intelligence
- Technology
- Open Source
- Free
website: https://www.yourtrace.online/
---
