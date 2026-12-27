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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/szuruszuru-pl/security/szuruszuru-pl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/szuruszuru-pl-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/szuruszuru-pl/llms/szuruszuru-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/szuruszuru-pl-llms.txt
- group: other
  href: https://artifacts.apis.io/szuruszuru-pl/hosts/szuruszuru-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/szuruszuru-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/szuruszuru-pl/vendors/szuruszuru-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/szuruszuru-pl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/szuruszuru-pl/security/szuruszuru-pl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/szuruszuru-pl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/szuruszuru-pl/security/szuruszuru-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/szuruszuru-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://szuruszuru.pl/
coverage:
  checked: '2026-11-26'
  detail: The provider's website returns a JavaScript‑rendered page with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://szuruszuru.pl/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: 'szuruszuru-pl is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-26'
name: szuruszuru-pl
nav: Providers
network: true
overview: szuruszuru-pl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 35
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 4.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 9.5
  previous_composite: 4.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: szuruszuru-pl Domain Security
  slug: szuruszuru-pl-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: szuruszuru-pl Vulnerability Disclosure
  slug: szuruszuru-pl-vulnerability-disclosure
  summary_line: no policy recorded
slug: szuruszuru-pl
tags:
- Company
website: https://szuruszuru.pl/
---
