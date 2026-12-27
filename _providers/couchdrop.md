---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/couchdrop/plans/couchdrop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/couchdrop-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.couchdrop.io/privacy
- group: auth
  href: https://artifacts.apis.io/couchdrop/authentication/couchdrop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/couchdrop-authentication.yml
- group: agent
  href: https://artifacts.apis.io/couchdrop/llms/couchdrop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/couchdrop-llms.txt
- group: agent
  href: https://artifacts.apis.io/couchdrop/well-known/couchdrop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/couchdrop-well-known.yml
- group: other
  href: https://artifacts.apis.io/couchdrop/hosts/couchdrop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/couchdrop-hosts.yml
- group: other
  href: https://artifacts.apis.io/couchdrop/vendors/couchdrop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/couchdrop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/couchdrop/security/couchdrop-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/couchdrop-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/couchdrop/security/couchdrop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/couchdrop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.couchdrop.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.couchdrop.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.couchdrop.io/
- group: docs
  title: ''
  type: APIReference
  url: https://www.couchdrop.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.couchdrop.io/
- group: operate
  title: ''
  type: Support
  url: https://www.couchdrop.io/support?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://www.couchdrop.io/updates
- group: commercial
  title: ''
  type: Pricing
  url: https://www.couchdrop.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.couchdrop.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.couchdrop.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/couchdrop/workspace
- group: other
  href: https://artifacts.apis.io/couchdrop/privacy/couchdrop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/couchdrop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/couchdrop/compliance/couchdrop-compliance.yml
  title: ''
  type: Attestations
  url: compliance/couchdrop-compliance.yml
coverage:
  checked: '2026-10-19'
  detail: Docs are public HTML without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://docs.couchdrop.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: Couchdrop provides cloud-based SFTP, FTP, and managed file transfer solutions, enabling businesses to send and receive files securely across platforms. Their platform offers file automation workflows without code, integration with popular services, transfer shield for data loss prevention, and support for webhooks, AS2 messaging, and B2B connections. Targeted at data, HR, support, and engineering teams, Couchdrop aims to simplify secure data exchange and integration in the cloud.
image: https://www.couchdrop.io/hubfs/Feaure%20Image%20-%20Logo%20with%20text-2.png
layout: provider
modified: '2026-10-19'
name: Couchdrop
nav: Providers
network: true
overview: 'Couchdrop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include File Transfer, SFTP, Automation, Integration, and Cloud.


  Couchdrop''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Couchdrop Plans Pricing
  plan_count: 1
  slug: couchdrop-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 30.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/couchdrop/couchdrop-2026-11-03T125429.png
security:
- kind: authentication
  name: Couchdrop Authentication
  slug: couchdrop-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Couchdrop Domain Security
  slug: couchdrop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Couchdrop Trust Center
  slug: couchdrop-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: couchdrop
tags:
- File Transfer
- SFTP
- Automation
- Integration
- Cloud
website: https://www.couchdrop.io/
---
