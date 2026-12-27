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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ledn provides crypto‑backed lending and custodial services with a developer API (no public spec discovered).
  name: Ledn API
  slug: ledn-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ledn/well-known/ledn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledn-well-known.yml
- group: other
  href: https://artifacts.apis.io/ledn/hosts/ledn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ledn-hosts.yml
- group: other
  href: https://artifacts.apis.io/ledn/vendors/ledn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ledn-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://platform.ledn.io/signup
- group: auth
  title: ''
  type: Security
  url: https://www.ledn.io/security
- group: other
  title: ''
  type: Leadership
  url: https://www.ledn.io/team
- group: docs
  title: ''
  type: Documentation
  url: https://help.ledn.io/
- group: auth
  href: https://artifacts.apis.io/ledn/security/ledn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ledn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ledn/security/ledn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ledn.io/
- group: company
  title: ''
  type: Blog
  url: https://www.ledn.io/blog
- group: operate
  title: ''
  type: Support
  url: https://help.ledn.io/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ledn.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ledn.io/legal/privacy-policy
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; attempts to fetch https://api.ledn.io/openapi.json returned 403.
  evidence:
  - status: 403
    url: https://api.ledn.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Ledn provides crypto‑backed lending and custodial services, allowing users to borrow against Bitcoin and other digital assets while retaining ownership. The platform offers Bitcoin‑backed loans, trade services, gold‑backed products, and private‑wealth solutions, emphasizing security, transparency, and regulatory compliance. Ledn operates under U.S. regulations, holds SOC 2 Type 2 certification, and publishes risk disclosures and proof‑of‑reserves reports to assure users of its financial stability and asset safety.
image: https://cdn.prod.website-files.com/67dd7d513168f4f6b7195946/6ad9fc61e6f5c7c63d9af59c_Ledn%20OG.jpg
layout: provider
modified: '2026-12-05'
name: Ledn
nav: Providers
network: true
overview: 'Ledn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Lending, Custody, and Financial Services.


  Ledn''s developer surface includes signup flow, documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ledn/ledn-2026-12-08T224243.png
security:
- kind: domain-security
  name: Ledn Domain Security
  slug: ledn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ledn Vulnerability Disclosure
  slug: ledn-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ledn
tags:
- Company
- Cryptocurrency
- Lending
- Custody
- Financial Services
website: https://www.ledn.io/
---
