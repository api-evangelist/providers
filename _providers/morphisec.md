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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/morphisec/llms/morphisec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morphisec-llms.txt
- group: agent
  href: https://artifacts.apis.io/morphisec/well-known/morphisec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morphisec-well-known.yml
- group: other
  href: https://artifacts.apis.io/morphisec/hosts/morphisec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morphisec-hosts.yml
- group: other
  href: https://artifacts.apis.io/morphisec/vendors/morphisec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/morphisec-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.morphisec.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.morphisec.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.morphisec.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.morphisec.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.morphisec.com/blog/
- group: auth
  href: https://artifacts.apis.io/morphisec/security/morphisec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morphisec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.morphisec.com
coverage:
  checked: '2026-12-16'
  detail: The main website returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.morphisec.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Morphisec is a prevention-first cybersecurity leader protecting over 9 million endpoints across 7,000+ organizations. It offers Automated Moving Target Defense technology that stops ransomware and advanced threats before they execute, providing a ransomware‑free guarantee and proactive, zero‑day resilience for Windows and Linux endpoints and servers.
image: https://www.morphisec.com/wp-content/uploads/2025/01/FEATURED.png
layout: provider
modified: '2026-12-16'
name: Morphisec
nav: Providers
network: true
overview: 'Morphisec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Endpoint Security, Ransomware Protection, Moving Target Defense, Cybersecurity, and Cloud Security.


  Morphisec''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Morphisec Domain Security
  slug: morphisec-domain-security
  summary_line: TLSv1.3 · DMARC
slug: morphisec
tags:
- Endpoint Security
- Ransomware Protection
- Moving Target Defense
- Cybersecurity
- Cloud Security
- Company
website: https://www.morphisec.com
---
