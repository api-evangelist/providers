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
  href: https://artifacts.apis.io/zomma/security/zomma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zomma-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://zommalabs.com/security
- group: auth
  href: https://artifacts.apis.io/zomma/security/zomma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zomma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zommalabs.com
- group: company
  title: ''
  type: Blog
  url: https://zommalabs.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zommalabs.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://zommalabs.com/call
- group: other
  href: https://artifacts.apis.io/zomma/privacy/zomma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zomma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zomma/compliance/zomma-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zomma-compliance.yml
created: '2026-07-17'
description: Zomma (Zomma Labs) is a Y Combinator (Summer 2026) startup building AI agents that automate repetitive back-office operations for investment firms — hedge funds, asset managers, and fintech companies. Rather than integrating through traditional APIs, its computer-use agents perceive and operate existing portals, desktop applications, and PDFs the way a human would (clicking, reading, typing) to handle reconciliation, client onboarding, KYC, and investor reporting, with human approval required before any submission. Zomma also markets a developer-facing computer-use API ("plug Hermes, Claude, or your own agent into our API") that is currently waitlist / pre-general availability with no public specification, SDK, or documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zomma.png
layout: provider
modified: '2026-07-21'
name: Zomma
nav: Providers
network: true
overview: 'Zomma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Computer Use, Automation, and Fintech.


  Zomma''s developer surface includes engineering blog, signup flow, and 7 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zomma/zomma-2026-09-02T171830.png
security:
- kind: domain-security
  name: Zomma Domain Security
  slug: zomma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zomma Trust Center
  slug: zomma-trust-center
  summary_line: SOC 2, GDPR
slug: zomma
tags:
- Company
- AI Agents
- Computer Use
- Automation
- Fintech
- Back Office
- Reconciliation
- KYC
- Finance
website: https://zommalabs.com
---
