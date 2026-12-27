---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: API documentation is referenced but no machine‑readable contract was found.
  name: NexaLink API
  slug: nexalink-api
artifact_total: 5
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://nexalink.co/guides/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://nexalink.co/guides
- group: commercial
  href: https://artifacts.apis.io/nexalink-co/plans/nexalink-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexalink-co-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nexalink.co/security
- group: agent
  href: https://artifacts.apis.io/nexalink-co/llms/nexalink-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexalink-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexalink-co/well-known/nexalink-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexalink-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexalink-co/hosts/nexalink-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexalink-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexalink-co/vendors/nexalink-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexalink-co-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://nexalink.co/security
- group: operate
  title: ''
  type: Roadmap
  url: https://nexalink.co/roadmap
- group: start
  title: ''
  type: Login
  url: https://nexalink.co/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://nexalink.co/changelog
- group: auth
  href: https://artifacts.apis.io/nexalink-co/security/nexalink-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexalink-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexalink-co/security/nexalink-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexalink-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexalink-co/security/nexalink-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexalink-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexalink.co/
- group: operate
  title: ''
  type: Support
  url: https://nexalink.co/support
- group: company
  title: ''
  type: Blog
  url: https://nexalink.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nexalink.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexalink.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexalink.co/privacy
coverage:
  checked: '2026-11-19'
  detail: Guides page provides documentation but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was discoverable.
  evidence:
  - status: 0
    url: https://api.nexalink.co/openapi.json
  - status: 404
    url: https://nexalink.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NexaLink provides a 3‑in‑1 platform that replaces paper business cards with a digital identity, offers AI‑powered receipt scanning, and a personal CRM. Founded by the makers of WebMobi, it serves professionals in over 150 countries, delivering free‑forever plans and paid upgrades for its Scanner and Card apps. The service emphasizes privacy, SOC 2 and GDPR compliance, and integrates with accounting and CRM tools.
image: https://nexalink.co/opengraph-image?d4b6b21d23590a2c
layout: provider
modified: '2026-11-19'
name: NexaLink
nav: Providers
network: true
overview: 'NexaLink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Networking, Artificial Intelligence, Receipt-Scanning, and CRM.


  NexaLink''s developer surface includes getting-started guide, documentation, changelog, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: NexaLink Plans Pricing
  plan_count: 8
  slug: nexalink-co-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 30.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 32.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NexaLink Domain Security
  slug: nexalink-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NexaLink Vulnerability Disclosure
  slug: nexalink-co-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: NexaLink Trust Center
  slug: nexalink-co-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: nexalink-co
tags:
- Business
- Networking
- Artificial Intelligence
- Receipt-Scanning
- CRM
website: https://nexalink.co/
---
