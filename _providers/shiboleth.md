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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  title: ''
  type: Security
  url: https://shiboleth.ai/security
- group: other
  href: https://artifacts.apis.io/shiboleth/hosts/shiboleth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shiboleth-hosts.yml
- group: other
  href: https://artifacts.apis.io/shiboleth/vendors/shiboleth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shiboleth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shiboleth/security/shiboleth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiboleth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shiboleth.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shiboleth.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shiboleth.ai/terms
- group: start
  title: ''
  type: Login
  url: https://dev.shiboleth.app/partner/complaints/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://shiboleth.ai/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://shiboleth.ai/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: 'Shiboleth sells a login-gated compliance web app (Login goes to dev.shiboleth.app/accounts/login); its Framer site (sitemap: /, /privacy-policy, /terms, /security, /page) publishes no developer docs, API reference, llms.txt or contract, and /docs returns 404.'
  evidence:
  - status: 200
    url: https://www.shiboleth.ai/
  - status: 200
    url: https://shiboleth.ai/sitemap.xml
  - status: 404
    url: https://shiboleth.ai/docs
  - status: 404
    url: https://shiboleth.ai/llms.txt
  - status: 200
    url: https://dev.shiboleth.app/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Shiboleth provides an integrated platform that automates compliance operations monitoring and testing workflows. It offers features such as complaint management, call monitoring with live transcription, issue management, marketing material review, regulatory compliance testing for TILA, SCRA, FCRA, REG E, UDAAP, and OFAC geofencing. The platform includes workflow tools, a shared communication portal, and advanced analytics for stakeholder management.
image: https://framerusercontent.com/assets/qeJfYTDHbJFJ3NIFP0Rv4AjB730.png
layout: provider
modified: '2026-12-23'
name: Shiboleth
nav: Providers
network: true
overview: Shiboleth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, Quality Assurance, Complaint Management, Call Monitoring, and Issue Management.
random_paper: 2
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 15.1
      score: 21.5
      weight: 0.15
    base: 11.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shiboleth Domain Security
  slug: shiboleth-domain-security
  summary_line: TLSv1.3 · HSTS
slug: shiboleth
tags:
- Compliance
- Quality Assurance
- Complaint Management
- Call Monitoring
- Issue Management
- Marketing Review
- OFAC Geofencing
website: https://www.shiboleth.ai/
---
