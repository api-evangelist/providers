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
- description: Guest Access Codes API documented at docs.nilesecure.com/guest-access-codes-api.md
  name: Guest Access Codes API
  slug: guest-access-codes-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/nilesecure/changelog/nilesecure-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nilesecure-changelog.yml
- group: agent
  href: https://artifacts.apis.io/nilesecure/llms/nilesecure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nilesecure-llms.txt
- group: agent
  href: https://artifacts.apis.io/nilesecure/well-known/nilesecure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nilesecure-well-known.yml
- group: other
  href: https://artifacts.apis.io/nilesecure/hosts/nilesecure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nilesecure-hosts.yml
- group: other
  href: https://artifacts.apis.io/nilesecure/vendors/nilesecure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nilesecure-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://nilesecure.com/service-catalog/trust/
- group: operate
  title: ''
  type: Support
  url: https://support.nilesecure.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nilesecure.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nilesecure.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://nilesecure.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://nilesecure.com/company/news/
- group: company
  title: ''
  type: Blog
  url: https://nilesecure.com/blog/dont-wait-for-a-breach/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nilesecure.com/tLsL-getting-started-with-trust-service
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nilesecure.com/
- group: auth
  href: https://artifacts.apis.io/nilesecure/security/nilesecure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nilesecure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nilesecure.com
created: '2026-12-17'
description: Nile provides Secure Network-as-a-Service (Secure NaaS), delivering wired and wireless networking hardware and security functions as a subscription‑based service. The offering is built on a Zero Trust fabric and AI‑driven autonomous operations, allowing enterprises, campuses, warehouses, and healthcare facilities to obtain secure, scalable connectivity without procuring or managing LAN equipment. Nile also offers professional and lifecycle services to support lean IT teams with planning, deployment, and ongoing operation.
image: https://nilesecure.com/wp-content/uploads/2026/07/venn-ai-1.svg
layout: provider
modified: '2026-12-17'
name: Nile
nav: Providers
network: true
overview: 'Nile is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Network as a Service, Secure Networking, Zero Trust, AI Networking, and Enterprise IT.


  Nile''s developer surface includes changelog, support, pricing, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 20.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nile Domain Security
  slug: nilesecure-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nilesecure
tags:
- Network as a Service
- Secure Networking
- Zero Trust
- AI Networking
- Enterprise IT
- Managed Service
- Cloud Networking
website: https://nilesecure.com
---
