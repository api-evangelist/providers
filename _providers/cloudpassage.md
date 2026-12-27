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
- group: agent
  href: https://artifacts.apis.io/cloudpassage/llms/cloudpassage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudpassage-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudpassage/hosts/cloudpassage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudpassage-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudpassage/vendors/cloudpassage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudpassage-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://fidelissecurity.com/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fidelissecurity.com/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://fidelissecurity.com/security/
- group: start
  title: ''
  type: Sandbox
  url: https://fidelissecurity.com/resource/datasheet/sandbox/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fidelissecurity.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://fidelissecurity.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://fidelissecurity.com/leadership/
- group: auth
  href: https://artifacts.apis.io/cloudpassage/security/cloudpassage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudpassage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fidelissecurity.com/
- group: other
  href: https://artifacts.apis.io/cloudpassage/privacy/cloudpassage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudpassage-privacy-policy.yml
coverage:
  checked: '2026-10-09'
  detail: The developer portal is a JavaScript‑rendered site with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://fidelissecurity.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-09'
description: CloudPassage, now operating as Fidelis Security, provides cloud security posture management, workload protection, and threat detection solutions. The company offers a unified XDR platform that integrates endpoint, network, cloud, and identity security, helping organizations detect, investigate, and respond to threats across their environments. Fidelis Security continues the CloudPassage legacy of delivering comprehensive cloud security services to enterprises worldwide.
image: https://fidelissecurity.com/wp-content/uploads/2026/04/Fidelis-Security-Open-Grapg.webp
layout: provider
modified: '2026-10-09'
name: CloudPassage
nav: Providers
network: true
overview: 'CloudPassage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  CloudPassage''s developer surface includes sandbox and 12 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 13.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudpassage/cloudpassage-2026-11-03T124538.png
security:
- kind: domain-security
  name: CloudPassage Domain Security
  slug: cloudpassage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloudpassage
tags:
- Company
website: https://fidelissecurity.com/
---
