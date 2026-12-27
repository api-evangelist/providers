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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.edgescan.com/compliance/
- group: agent
  href: https://artifacts.apis.io/edgescan/llms/edgescan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edgescan-llms.txt
- group: agent
  href: https://artifacts.apis.io/edgescan/well-known/edgescan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edgescan-well-known.yml
- group: other
  href: https://artifacts.apis.io/edgescan/hosts/edgescan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgescan-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgescan/vendors/edgescan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgescan-vendors.yml
- group: build
  href: https://artifacts.apis.io/edgescan/packages/edgescan-packages.yml
  title: ''
  type: SDKs
  url: packages/edgescan-packages.yml
- group: build
  href: https://artifacts.apis.io/edgescan/packages/edgescan-packages.yml
  title: ''
  type: Packages
  url: packages/edgescan-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.edgescan.com/features/support/
- group: start
  title: ''
  type: SignUp
  url: https://info.edgescan.com/register-for-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edgescan.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.edgescan.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.edgescan.com/blog/
- group: auth
  href: https://artifacts.apis.io/edgescan/security/edgescan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/edgescan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/edgescan/security/edgescan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgescan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgescan.com/
- group: other
  href: https://artifacts.apis.io/edgescan/privacy/edgescan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edgescan-privacy-policy.yml
coverage:
  checked: '2026-10-20'
  detail: API documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.edgescan.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-20'
description: Edgescan provides a continuous exposure validation platform that combines automated vulnerability scanning with expert human assessment. Their services include API security testing, dynamic application security testing, penetration testing as a service, network vulnerability management, and attack surface management. The company helps organizations identify, prioritize, and remediate security risks across cloud, web, and mobile environments, delivering actionable insights and compliance support.
image: https://a146b270.delivery.rocketcdn.me/wp-content/uploads/2024/08/Main-Featured-Image.jpg
layout: provider
modified: '2026-10-20'
name: Edgescan
nav: Providers
network: true
overview: 'Edgescan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Vulnerability Management, API Testing, and Cloud.


  Edgescan''s developer surface includes support, signup flow, engineering blog, and 13 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 15.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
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
screenshot: https://apis.io/screenshots/edgescan/edgescan-2026-11-03T131310.png
security:
- kind: domain-security
  name: Edgescan Domain Security
  slug: edgescan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Edgescan Trust Center
  slug: edgescan-trust-center
  summary_line: PCI DSS, GDPR
slug: edgescan
tags:
- Company
- Security
- Vulnerability Management
- API Testing
- Cloud
website: https://edgescan.com/
---
