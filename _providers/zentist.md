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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://zentist.io
- group: company
  title: ''
  type: Blog
  url: https://zentist.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.zentist.io/auth/login
- group: start
  title: ''
  type: Login
  url: https://app.zentist.io/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zentist.io/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@zentist.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zentist
- group: auth
  href: https://artifacts.apis.io/zentist/security/zentist-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zentist-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zentist.io/
- group: auth
  href: https://artifacts.apis.io/zentist/security/zentist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zentist-domain-security.yml
- group: other
  href: https://artifacts.apis.io/zentist/privacy/zentist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zentist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zentist/compliance/zentist-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zentist-compliance.yml
created: '2026-07-17'
description: Zentist is a cloud-based revenue cycle management (RCM) platform built specifically for dental support organizations (DSOs) and multi-location dental practices. Its flagship product, Remit AI, uses artificial intelligence to automate electronic remittance advice (ERA) and explanation of benefits (EOB) parsing, payment posting, denial and adjustment categorization, and claims status tracking, while Cavi AR drives intelligent accounts-receivable follow-up. Executive dashboards deliver practice-level and organization-wide analytics. Trusted by more than 400 DSOs, Zentist reports doubling RCM productivity and cutting the cash-to-claim cycle in half within the first 100 days. This profile is maintained in the API Evangelist network; Zentist operates as a login-gated SaaS application with no public developer API surface at this time.
image: https://avatars.githubusercontent.com/u/64710498?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zentist.io over HTTP.
  name: Zentist MCP Server
  slug: zentist
modified: '2026-07-21'
name: Zentist
nav: Providers
network: true
overview: 'Zentist is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Revenue Cycle Management, Healthcare IT, and Claims Processing.


  Zentist''s developer surface includes engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 16.6
      score: 9.8
      weight: 0.15
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 12.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zentist/zentist-2026-09-02T171625.png
security:
- kind: domain-security
  name: Zentist Domain Security
  slug: zentist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zentist Trust Center
  slug: zentist-trust-center
  summary_line: SOC 2, HIPAA
slug: zentist
tags:
- Company
- Dental
- Revenue Cycle Management
- Healthcare IT
- Claims Processing
- Payments
- Insurance
- Software-as-a-Service
- Artificial Intelligence
website: https://zentist.io
---
