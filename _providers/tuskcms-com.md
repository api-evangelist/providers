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
  href: https://artifacts.apis.io/tuskcms-com/security/tuskcms-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tuskcms-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/tuskcms-com/llms/tuskcms-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tuskcms-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tuskcms-com/well-known/tuskcms-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tuskcms-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tuskcms-com/well-known/tuskcms-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tuskcms-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tuskcms-com/hosts/tuskcms-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tuskcms-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tuskcms-com/vendors/tuskcms-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tuskcms-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tuskcms-com/packages/tuskcms-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tuskcms-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tuskcms-com/packages/tuskcms-com-packages.yml
  title: ''
  type: Packages
  url: packages/tuskcms-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/tuskcms-com/security/tuskcms-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tuskcms-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tuskcms-com/security/tuskcms-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuskcms-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tuskcms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tuskcms.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tuskcms.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://tuskcms.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tuskcms.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tuskcms.com/terms
coverage:
  checked: '2026-11-27'
  detail: Provider documentation at https://tuskcms.com/docs is HTML without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://tuskcms.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Tusk CMS provides a client‑editing platform for AI‑generated websites, allowing site owners to grant their clients a simple login to modify text, photos, PDFs and files without touching the underlying code or hosting. The service integrates with any static or Jamstack site, supports popular AI tools, and offers a free starter tier with no credit‑card required. It emphasizes ownership of code and hosting while delivering a live‑preview editor for seamless content updates.
image: https://tuskcms.com/brand/tusk-og.png
layout: provider
modified: '2026-11-27'
name: Tusk CMS
nav: Providers
network: true
overview: 'Tusk CMS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Artificial Intelligence, Client Editing, JAMstack, and Software-as-a-Service.


  Tusk CMS''s developer surface includes documentation, pricing, support, and 13 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 13.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tusk CMS Domain Security
  slug: tuskcms-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Tusk CMS Vulnerability Disclosure
  slug: tuskcms-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tuskcms-com
tags:
- CMS
- Artificial Intelligence
- Client Editing
- JAMstack
- Software-as-a-Service
website: https://tuskcms.com/
---
