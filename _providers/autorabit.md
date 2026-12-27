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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.autorabit.com/trust-center/
- group: agent
  href: https://artifacts.apis.io/autorabit/llms/autorabit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autorabit-llms.txt
- group: agent
  href: https://artifacts.apis.io/autorabit/well-known/autorabit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autorabit-well-known.yml
- group: other
  href: https://artifacts.apis.io/autorabit/hosts/autorabit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autorabit-hosts.yml
- group: other
  href: https://artifacts.apis.io/autorabit/vendors/autorabit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autorabit-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.autorabit.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autorabit.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.autorabit.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.autorabit.com/blog/
- group: auth
  href: https://artifacts.apis.io/autorabit/security/autorabit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autorabit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/autorabit/security/autorabit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autorabit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autorabit.com/
- group: other
  href: https://artifacts.apis.io/autorabit/privacy/autorabit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autorabit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autorabit/compliance/autorabit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/autorabit-compliance.yml
coverage:
  checked: 2026-09-26
  detail: Documentation pages return HTML shells and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://go.autorabit.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: AutoRABIT provides a Salesforce DevSecOps platform that secures and accelerates development, offering CI/CD, code quality, backup & recovery, and security posture management. It helps regulated enterprises ensure compliance, reduce risk, and deploy confidently with built‑in security features across its suite of products.
layout: provider
modified: '2026-09-26'
name: AutoRABIT
nav: Providers
network: true
overview: 'AutoRABIT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Salesforce, DevSecOps, CI/CD, Compliance, and Automation.


  AutoRABIT''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 12.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autorabit/autorabit-2026-10-11T101008.png
security:
- kind: domain-security
  name: AutoRABIT Domain Security
  slug: autorabit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AutoRABIT Trust Center
  slug: autorabit-trust-center
  summary_line: FedRAMP
slug: autorabit
tags:
- Salesforce
- DevSecOps
- CI/CD
- Compliance
- Automation
website: https://www.autorabit.com/
---
