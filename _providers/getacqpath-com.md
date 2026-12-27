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
api_count: 1
apis:
- description: AcqPath provides rights declarations and acquisition plan APIs.
  name: AcqPath API
  slug: acqpath-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/getacqpath-com/conformance/getacqpath-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getacqpath-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getacqpath-com/llms/getacqpath-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getacqpath-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getacqpath-com/hosts/getacqpath-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getacqpath-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getacqpath-com/vendors/getacqpath-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getacqpath-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://getacqpath.com/docs
- group: auth
  href: https://artifacts.apis.io/getacqpath-com/security/getacqpath-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getacqpath-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getacqpath.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getacqpath.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getacqpath.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.getacqpath.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://status.getacqpath.com
- group: commercial
  title: ''
  type: Pricing
  url: https://getacqpath.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getacqpath.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getacqpath.com/privacy.html
created: '2026-11-09'
description: AcqPath provides an API that records and preserves source‑rights declarations for content accessed by AI workflows. It checks eligible public HTTPS URLs for machine‑readable rights signals, returns signed evidence records with timestamps and provenance, and lets customers apply their own policy decisions. The service is aimed at developers integrating crawlers, RAG pipelines, or other agents that ingest web content.
layout: provider
modified: '2026-11-09'
name: AcqPath
nav: Providers
network: true
overview: 'AcqPath is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Source‑rights, AI workflow, and RAG integration.


  AcqPath''s developer surface includes API reference, documentation, getting-started guide, support, pricing, and 9 more developer resources.'
plans:
- name: AcqPath Plans Pricing
  plan_count: 0
  slug: getacqpath-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getacqpath-com/getacqpath-com-2026-12-08T211932.png
security:
- kind: domain-security
  name: AcqPath Domain Security
  slug: getacqpath-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getacqpath-com
tags:
- Source‑rights
- AI workflow
- RAG integration
website: https://getacqpath.com/
---
