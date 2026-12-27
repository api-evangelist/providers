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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.validity.com/
- group: agent
  href: https://artifacts.apis.io/validityf3ea/llms/validityf3ea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/validityf3ea-llms.txt
- group: agent
  href: https://artifacts.apis.io/validityf3ea/well-known/validityf3ea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/validityf3ea-well-known.yml
- group: other
  href: https://artifacts.apis.io/validityf3ea/hosts/validityf3ea-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/validityf3ea-hosts.yml
- group: other
  href: https://artifacts.apis.io/validityf3ea/vendors/validityf3ea-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/validityf3ea-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.validity.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.validity.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.validity.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.validity.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.validity.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.validity.com/blog
- group: auth
  href: https://artifacts.apis.io/validityf3ea/security/validityf3ea-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/validityf3ea-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/validityf3ea/security/validityf3ea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/validityf3ea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://validity.com
coverage:
  checked: '2026-12-25'
  detail: No public developer program or API documentation discovered; attempts to fetch OpenAPI spec returned 403.
  evidence:
  - status: 403
    url: https://api.validity.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Validity provides an AI‑powered email platform that helps teams send smarter, reduce risk, and perform with confidence. Its technology is trained on the world’s largest email data network, offering capabilities such as deliverability insights, brand protection, and engagement analytics. The platform serves enterprises and marketers seeking to improve email performance while ensuring compliance and security.
layout: provider
modified: '2026-12-24'
name: Validity
nav: Providers
network: true
overview: 'Validity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, Deliverability, Artificial Intelligence, Data Intelligence, and Email Testing.


  Validity''s developer surface includes support, pricing, engineering blog, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 14.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Validity Domain Security
  slug: validityf3ea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Validity Trust Center
  slug: validityf3ea-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: validityf3ea
tags:
- Email Marketing
- Deliverability
- Artificial Intelligence
- Data Intelligence
- Email Testing
- Competitive Intelligence
website: https://validity.com
---
