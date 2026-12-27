---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/oreilly-com/mcp/oreilly-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/oreilly-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oreilly-com/well-known/oreilly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oreilly-com-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/oreilly-com/plans/oreilly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oreilly-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oreilly.com/
- group: agent
  href: https://artifacts.apis.io/oreilly-com/llms/oreilly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oreilly-com-llms.txt
- group: other
  href: https://artifacts.apis.io/oreilly-com/hosts/oreilly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oreilly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oreilly-com/vendors/oreilly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oreilly-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oreilly.com/search/skills/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.oreilly.com/press/
- group: start
  title: ''
  type: Login
  url: https://www.oreilly.com/member/login/?next=
- group: auth
  href: https://artifacts.apis.io/oreilly-com/security/oreilly-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oreilly-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oreilly-com/security/oreilly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oreilly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oreilly.com/
- group: operate
  title: ''
  type: Support
  url: https://www.oreilly.com/online-learning/support/
- group: company
  title: ''
  type: Blog
  url: https://www.oreilly.com/radar/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oreilly.com/online-learning/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oreilly.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oreilly.com/privacy.html
- group: commercial
  href: https://artifacts.apis.io/oreilly-com/terms/oreilly-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oreilly-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oreilly-com/privacy/oreilly-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oreilly-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oreilly-com/eligibility/oreilly-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oreilly-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oreilly-com/data-license/oreilly-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oreilly-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: MCP endpoint https://api.oreilly.com/mcp returns 403, indicating access is gated behind authentication.
  evidence:
  - status: 403
    url: https://api.oreilly.com/mcp
  reason: partner-login
  state: gated
created: '2026-10-30'
description: O'Reilly Media provides technology and business training through its learning platform, offering books, online courses, live training, and conferences. It serves individuals and organizations seeking to build skills in software development, data, cloud, AI, and more, with a focus on practical, up‑to‑date content and expert instruction.
image: https://cdn.oreillystatic.com/oreilly/images/oreilly-social-200.png
layout: provider
modified: '2026-10-30'
name: oreilly-com
nav: Providers
network: true
overview: 'oreilly-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Technology, Training, and Publishing.


  oreilly-com''s developer surface includes support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: oreilly-com Plans Pricing
  plan_count: 5
  slug: oreilly-com-plans-pricing
random_paper: 12
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 18.4
      score: 22.0
      weight: 0.15
    base: 26.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.62
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oreilly-com/oreilly-com-2026-11-03T140725.png
security:
- kind: domain-security
  name: oreilly-com Domain Security
  slug: oreilly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: oreilly-com Trust Center
  slug: oreilly-com-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: oreilly-com
tags:
- Company
- Education
- Technology
- Training
- Publishing
website: https://oreilly.com/
---
