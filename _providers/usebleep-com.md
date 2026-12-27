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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/usebleep-com/hosts/usebleep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usebleep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usebleep-com/vendors/usebleep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usebleep-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usebleep-com/security/usebleep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usebleep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usebleep.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usebleep.com/en/connect
- group: docs
  title: ''
  type: Documentation
  url: https://usebleep.com/en/approach
- group: docs
  title: ''
  type: APIReference
  url: https://usebleep.com/en
- group: start
  title: ''
  type: GettingStarted
  url: https://usebleep.com/en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usebleep
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usebleep.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usebleep.com/en/privacy
coverage:
  checked: '2026-11-27'
  detail: The site provides no public API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://usebleep.com/en
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Bleep provides an AI‑driven workforce platform that automates high‑volume back‑office tasks such as logistics, procurement, BPO, sales and support. By deploying intelligent agents in Slack and other tools, Bleep helps mid‑size companies reduce manual effort, improve accuracy, and accelerate operations through conversational automation and seamless integration with existing enterprise systems.
image: https://usebleep.com/en/opengraph-image/default?12aacedfe22f1134
layout: provider
modified: '2026-11-27'
name: Bleep
nav: Providers
network: true
overview: 'Bleep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Workforce, Operations Automation, Logistics, Procurement, and BPO.


  Bleep''s developer surface includes documentation, API reference, getting-started guide, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.0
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
    developer_ergonomics: 37.2
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bleep Domain Security
  slug: usebleep-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usebleep-com
tags:
- AI Workforce
- Operations Automation
- Logistics
- Procurement
- BPO
- Sales support
- Slack Integration
- Workflow Automation
website: https://usebleep.com/
---
