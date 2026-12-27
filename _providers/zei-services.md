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
- description: Compliance platform API for managing risk assessment, monitoring, and reporting under Italian Legislative Decree 231.
  name: ZEI 231 API
  slug: zei-231-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/zei-services/llms/zei-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zei-services-llms.txt
- group: agent
  href: https://artifacts.apis.io/zei-services/well-known/zei-services-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zei-services-well-known.yml
- group: other
  href: https://artifacts.apis.io/zei-services/hosts/zei-services-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zei-services-hosts.yml
- group: other
  href: https://artifacts.apis.io/zei-services/vendors/zei-services-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zei-services-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zei-services/security/zei-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zei-services-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zei.services/
- group: docs
  title: ''
  type: Documentation
  url: https://zei.services/guida
- group: operate
  title: ''
  type: Support
  url: https://zei.services/supporto
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zei.services/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zei.services/termini
coverage:
  checked: '2026-11-29'
  detail: OpenAPI endpoint https://zei.services/openapi.json returns an HTML page instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://zei.services/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: ZEI 231 is a compliance platform that provides a digital register for the Italian Legislative Decree 231, enabling companies to manage risk assessment, monitoring, and reporting. In partnership with CO.DE, ZEI offers tools for process mapping, protocol management, and AI‑assisted interaction, targeting firms seeking to implement and maintain 231 compliance. The service is web‑based, integrates with AI assistants like Claude and ChatGPT, and is founded by former Amazon AI product manager Vittorio Zoldan.
image: https://zei.services/landing/og.jpg
layout: provider
modified: '2026-11-29'
name: ZEI 231
nav: Providers
network: true
overview: 'ZEI 231 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  ZEI 231''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: ZEI 231 Domain Security
  slug: zei-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zei-services
tags:
- Company
website: https://zei.services/
---
