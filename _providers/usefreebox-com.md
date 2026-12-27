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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Freebox Agentic Access
  operation_count: 3
  slug: usefreebox-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://usefreebox.com
  baseurl_source: declared
  description: The Ebay API from Freebox — 1 operation(s) for ebay.
  name: Freebox eBay API
  slug: usefreebox-com-ebay-api
- baseURL: https://usefreebox.com
  baseurl_source: declared
  description: The Estimate API from Freebox — 1 operation(s) for estimate.
  name: Freebox Estimate API
  slug: usefreebox-com-estimate-api
- baseURL: https://usefreebox.com
  baseurl_source: declared
  description: The Near Me API from Freebox — 1 operation(s) for near me.
  name: Freebox Near Me API
  slug: usefreebox-com-near-me-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/usefreebox-com/agentic-access/usefreebox-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usefreebox-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/usefreebox-com/rules/usefreebox-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usefreebox-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usefreebox-com/conformance/usefreebox-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usefreebox-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usefreebox-com/llms/usefreebox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usefreebox-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usefreebox-com/well-known/usefreebox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usefreebox-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usefreebox-com/hosts/usefreebox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usefreebox-com-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://usefreebox.com/worth/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usefreebox.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://usefreebox.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://usefreebox.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://usefreebox.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/usefreebox-com/security/usefreebox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usefreebox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usefreebox.com/
created: '2026-11-27'
description: Freebox provides a platform that automates the discovery and acquisition of free local giveaways such as electronics, tools, and appliances posted on various online marketplaces. By continuously monitoring multiple boards across dozens of cities, Freebox alerts users to high‑value items, facilitates pickup logistics, and can automatically list items for resale on eBay, enabling a zero‑capital side‑income stream. The service includes AI‑driven assistance, subscription plans, and a mobile app for on‑the‑go management.
image: https://usefreebox.com/api/card?title=Turn%20%240%20local%20giveaways%20into%20automated%20side%20income&tier=hot
layout: provider
modified: '2026-11-27'
name: Freebox
nav: Providers
network: true
overview: 'Freebox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: eBay API, Estimate API, and Near Me API. Tagged areas include Company, Freebox, Giveaways, Automation, and Artificial Intelligence.


  The Freebox catalog on APIs.io includes 1 Spectral governance ruleset.


  Freebox''s developer surface includes sandbox, documentation, API reference, and 10 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Freebox API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: usefreebox-com-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 15.1
      score: 12.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Freebox Domain Security
  slug: usefreebox-com-domain-security
  summary_line: TLSv1.3
slug: usefreebox-com
tags:
- Company
- Freebox
- Giveaways
- Automation
- Artificial Intelligence
website: https://usefreebox.com/
---
