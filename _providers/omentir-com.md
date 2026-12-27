---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/omentir-com/llms/omentir-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omentir-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/omentir-com/well-known/omentir-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omentir-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/omentir-com/hosts/omentir-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omentir-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/omentir-com/vendors/omentir-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omentir-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/omentir-com/security/omentir-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/omentir-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/omentir-com/security/omentir-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omentir-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omentir.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://omentir.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omentir.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vanshyadav1408/Omentir
coverage:
  checked: '2026-11-19'
  detail: No public API documentation or machine‑readable contract was found; the listed API reference URL returns 404.
  evidence:
  - status: 404
    url: https://omentir.com/api
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: Omentir builds AI agents for sales and marketing, helping founders, SDRs, and small sales teams find potential buyers, organize them into groups, and run LinkedIn campaigns from their own accounts. The platform offers features like AI‑generated outreach messages, lead scoring, unified inbox, and open‑source self‑hosting, aiming to automate and accelerate outbound sales workflows.
image: https://omentir.com/omentir-og.png
layout: provider
modified: '2026-11-19'
name: Omentir
nav: Providers
network: true
overview: 'Omentir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Marketing, Lead Generation, and Automation.


  Omentir''s developer surface includes pricing and 9 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 10.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Omentir Domain Security
  slug: omentir-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Omentir Trust Center
  slug: omentir-com-trust-center
  summary_line: trust center published
slug: omentir-com
tags:
- Artificial Intelligence
- Sales
- Marketing
- Lead Generation
- Automation
- Company
website: https://omentir.com/
---
