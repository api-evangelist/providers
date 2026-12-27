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
- group: design
  href: https://artifacts.apis.io/grabbit-sh/conformance/grabbit-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grabbit-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grabbit-sh/llms/grabbit-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grabbit-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/grabbit-sh/well-known/grabbit-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grabbit-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/grabbit-sh/hosts/grabbit-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grabbit-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/grabbit-sh/vendors/grabbit-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grabbit-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grabbit.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grabbit.sh/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.grabbit.sh/pricing
- group: start
  title: ''
  type: Login
  url: https://www.grabbit.sh/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.grabbit.sh/blog/category/guides
- group: company
  title: ''
  type: Blog
  url: https://www.grabbit.sh/blog
- group: auth
  href: https://artifacts.apis.io/grabbit-sh/security/grabbit-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grabbit-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grabbit.sh/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://www.grabbit.sh/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Grabbit provides AI‑powered Reddit lead generation, enabling businesses to discover high‑intent brand mentions, buyer‑intent conversations, and sentiment analytics before competitors. The platform offers alerts, CSV exports, and MCP access, with a 7‑day free trial for new users.
image: https://www.grabbit.sh/og/grabbit-dark-og-1200x630.png
layout: provider
modified: '2026-11-10'
name: Grabbit
nav: Providers
network: true
overview: 'Grabbit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Lead Generation, Reddit Monitoring, Brand Monitoring, AI Lead Scoring, and Slack Integration.


  Grabbit''s developer surface includes pricing, documentation, engineering blog, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 17.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.82
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grabbit-sh/grabbit-sh-2026-12-08T213048.png
security:
- kind: domain-security
  name: Grabbit Domain Security
  slug: grabbit-sh-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: grabbit-sh
tags:
- Lead Generation
- Reddit Monitoring
- Brand Monitoring
- AI Lead Scoring
- Slack Integration
- Marketing
website: https://grabbit.sh/
---
