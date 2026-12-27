---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sequinai.com/
- group: commercial
  href: https://artifacts.apis.io/sequin/plans/sequin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sequin-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sequinai.trust.site/
- group: auth
  href: https://artifacts.apis.io/sequin/security/sequin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sequin-trust-center.yml
- group: other
  href: https://artifacts.apis.io/sequin/hosts/sequin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sequin-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sequin/security/sequin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sequinai.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.sequinai.com/privacy-policy.pdf
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.sequinai.com/privacy-policy.pdf
- group: other
  title: ''
  type: Subprocessors
  url: https://sequinai.trust.site/
coverage:
  checked: '2026-12-23'
  detail: Sequin AI sells a managed AI collections agent onboarded by flat-file/CSV exchange ("No engineering support or deep integration required"); its site links no API docs, and every docs/developer/api subdomain is a wildcard backend answering {"message":"Hello World"}.
  evidence:
  - status: 200
    url: https://sequinai.com/
  - status: 200
    url: https://developer.sequinai.com/
  - status: 200
    url: https://docs.sequinai.com/
  - status: 200
    url: https://sequinai.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sequin AI (Sequin Financial Inc., backed by Y Combinator) builds compliance-first AI voice and text agents for consumer loan servicing and debt collections. Its agent, Mary, handles outbound servicing, pre-charge-off collections, post-charge-off recovery, inbound after-hours calls, payment-link handoff and human warm transfers for U.S. credit card companies, lenders and servicers, with rules for CFPB, UDAAP, FCRA, FDCPA and TCPA and SOC 2 Type II controls. Pilots run on daily CSV or secure flat-file exchange; Sequin publishes no public developer API.
layout: provider
modified: '2026-12-23'
name: Sequin AI
nav: Providers
network: true
overview: 'Sequin AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice Agents, Debt Collections, and Loan Servicing.


  Sequin AI''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: Sequin AI Plans Pricing
  plan_count: 1
  slug: sequin-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Sequin AI Rate Limits
  slug: sequin-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 17.9
      score: 17.8
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sequin AI Domain Security
  slug: sequin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sequin AI Trust Center
  slug: sequin-trust-center
  summary_line: SOC 2 Type II
slug: sequin
tags:
- Company
- Artificial Intelligence
- Voice Agents
- Debt Collections
- Loan Servicing
- Financial Services
- Compliance
website: https://sequinai.com
---
