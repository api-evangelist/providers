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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/sunlightai-com/hosts/sunlightai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sunlightai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunlightai-com/vendors/sunlightai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sunlightai-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://sunlightai.com/blog/a-proud-moment-for-physician-independence/
- group: auth
  href: https://artifacts.apis.io/sunlightai-com/security/sunlightai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunlightai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunlightai.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunlightai.com/privacy/
- group: company
  title: ''
  type: Careers
  url: https://sunlightai.com/careers
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://sunlightai.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sunlightai.com/privacy/
coverage:
  checked: '2026-12-24'
  detail: sunlightai.com is a marketing site for Sunlight's RCM and insurance services with only Careers, Contact and Privacy pages, and /docs, /api, /developers, /openapi.json and /llms.txt all return 404 with no API host answering.
  evidence:
  - status: 200
    url: https://sunlightai.com/
  - status: 404
    url: https://sunlightai.com/docs
  - status: 404
    url: https://sunlightai.com/developers
  - status: 404
    url: https://sunlightai.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sunlight provides an operating system for independent medical practices, offering revenue cycle management (RCM) services such as billing, claims management, denial appeals, collections, out‑of‑network reimbursement, and revenue analytics. It also pilots insurance products for malpractice, disability, life, employee health, and group benefits, with additional income streams planned for the future.
image: https://sunlightai.com/images/social-share.jpg
layout: provider
modified: '2026-12-24'
name: Sunlight
nav: Providers
network: true
overview: 'Sunlight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Billing and Insurance.


  Sunlight''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 16.6
      score: 11.0
      weight: 0.15
    base: 6.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sunlight Domain Security
  slug: sunlightai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sunlightai-com
tags:
- Medical Billing
- Insurance
website: https://sunlightai.com
---
