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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.furtherai.com/security
- group: auth
  href: https://artifacts.apis.io/furtherai/well-known/furtherai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/furtherai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/furtherai/well-known/furtherai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/furtherai-well-known.yml
- group: other
  href: https://artifacts.apis.io/furtherai/hosts/furtherai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/furtherai-hosts.yml
- group: other
  href: https://artifacts.apis.io/furtherai/vendors/furtherai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/furtherai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.furtherai.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.furtherai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.furtherai.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.furtherai.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.furtherai.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.furtherai.com/
- group: auth
  href: https://artifacts.apis.io/furtherai/security/furtherai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/furtherai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/furtherai/security/furtherai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/furtherai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.furtherai.com/
coverage:
  checked: '2026-12-23'
  detail: Docs at https://docs.furtherai.com/openapi.json returned 401, no machine‑readable spec found.
  evidence:
  - status: 401
    url: https://docs.furtherai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: FurtherAI provides an AI platform for commercial insurance underwriting, claims, and policy operations. Leveraging advanced machine learning, it delivers high data accuracy and dramatically speeds up quote generation, enabling insurers to process applications faster and more efficiently. The service integrates with carrier systems, offering real-time insights and automation across the insurance lifecycle, supporting both large carriers and emerging insurtechs.
image: https://cdn.prod.website-files.com/67bce5e386b7ca213dda94ef/6953e855a94b89982f87028c_OG%20IMAGE.png
layout: provider
modified: '2026-12-16'
name: FurtherAI
nav: Providers
network: true
overview: 'FurtherAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Insurance, Underwriting, Claims, and Policy.


  FurtherAI''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 16.6
      score: 24.2
      weight: 0.15
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FurtherAI Domain Security
  slug: furtherai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: FurtherAI Trust Center
  slug: furtherai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: furtherai
tags:
- Artificial Intelligence
- Insurance
- Underwriting
- Claims
- Policy
website: https://www.furtherai.com/
---
