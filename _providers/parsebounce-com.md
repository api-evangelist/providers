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
api_count: 1
apis:
- description: API for email deliverability, tracking, and suppression management.
  name: ParseBounce API
  slug: parsebounce-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/parsebounce-com/llms/parsebounce-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parsebounce-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/parsebounce-com/well-known/parsebounce-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parsebounce-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/parsebounce-com/hosts/parsebounce-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parsebounce-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/parsebounce-com/vendors/parsebounce-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parsebounce-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/parsebounce-com/packages/parsebounce-com-packages.yml
  title: ''
  type: SDKs
  url: packages/parsebounce-com-packages.yml
- group: build
  href: https://artifacts.apis.io/parsebounce-com/packages/parsebounce-com-packages.yml
  title: ''
  type: Packages
  url: packages/parsebounce-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parsebounce.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parsebounce.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://parsebounce.com/pricing
- group: start
  title: ''
  type: Login
  url: https://parsebounce.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://parsebounce.com/docs/api
- group: auth
  href: https://artifacts.apis.io/parsebounce-com/security/parsebounce-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsebounce-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parsebounce.com/
coverage:
  checked: '2026-11-20'
  detail: API documentation at https://parsebounce.com/docs/api is a JavaScript‑rendered site with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://parsebounce.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: ParseBounce is an email deliverability platform built on top of existing email providers such as AWS SES, SendGrid, and Mailgun. It offers real‑time tracking of bounces, complaints, deliveries, and provides analytics, suppression management, and alerting. Users can send transactional and campaign emails through their own provider credentials or via ParseBounce’s built‑in sending infrastructure, with features like AI‑assisted assistance, webhook integration, and detailed deliverability insights.
image: https://parsebounce.com/opengraph-image?fe0e2251ed051af0
layout: provider
modified: '2026-11-20'
name: ParseBounce
nav: Providers
network: true
overview: 'ParseBounce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Deliverability, Software-as-a-Service, and Marketing.


  ParseBounce''s developer surface includes pricing, documentation, and 11 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 16.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.73
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ParseBounce Domain Security
  slug: parsebounce-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: parsebounce-com
tags:
- Email
- Deliverability
- Software-as-a-Service
- Marketing
website: https://parsebounce.com/
---
