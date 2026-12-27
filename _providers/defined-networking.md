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
- group: agent
  href: https://artifacts.apis.io/defined-networking/llms/defined-networking-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defined-networking-llms.txt
- group: auth
  href: https://artifacts.apis.io/defined-networking/well-known/defined-networking-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/defined-networking-security.txt
- group: auth
  href: https://artifacts.apis.io/defined-networking/well-known/defined-networking-defined-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/defined-networking-defined-security.txt
- group: auth
  href: https://artifacts.apis.io/defined-networking/well-known/defined-networking-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/defined-networking-api-security.txt
- group: agent
  href: https://artifacts.apis.io/defined-networking/well-known/defined-networking-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/defined-networking-well-known.yml
- group: other
  href: https://artifacts.apis.io/defined-networking/hosts/defined-networking-hosts.yml
  title: ''
  type: Hosts
  url: hosts/defined-networking-hosts.yml
- group: other
  href: https://artifacts.apis.io/defined-networking/vendors/defined-networking-vendors.yml
  title: ''
  type: Vendors
  url: vendors/defined-networking-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.defined.net/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.defined.net/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.defined.net/privacy/
- group: company
  title: ''
  type: Blog
  url: https://defined.net/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://nebula.defined.net/docs/guides/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.defined.net/
- group: auth
  href: https://artifacts.apis.io/defined-networking/security/defined-networking-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/defined-networking-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/defined-networking/security/defined-networking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defined-networking-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.defined.net
- group: commercial
  href: https://artifacts.apis.io/defined-networking/terms/defined-networking-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/defined-networking-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/defined-networking/privacy/defined-networking-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/defined-networking-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/defined-networking/eligibility/defined-networking-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/defined-networking-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/defined-networking/ai-preferences/defined-networking-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/defined-networking-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/defined-networking/data-license/defined-networking-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/defined-networking-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: The provider's website loads content via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://www.defined.net
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-22'
description: Defined Networking provides Managed Nebula, a managed overlay network that creates direct, encrypted connections between hosts without requiring VPN gateways or open inbound ports. The service supports remote access, drop‑in encryption, multi‑cloud deployment, and IoT/fleet telematics, enabling teams to securely connect laptops, servers, cloud instances, and mobile devices across NAT and firewalls.
image: https://www.defined.net/_astro/defined-og.BFgUxzT-_1C2TcO.webp
layout: provider
modified: '2026-10-22'
name: Defined Networking
nav: Providers
network: true
overview: 'Defined Networking is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Access, Encryption, Multi-Cloud, IoT, and NAT Traversal.


  Defined Networking''s developer surface includes engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 18.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.72
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defined-networking/defined-networking-2026-11-03T130446.png
security:
- kind: domain-security
  name: Defined Networking Domain Security
  slug: defined-networking-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Defined Networking Vulnerability Disclosure
  slug: defined-networking-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: defined-networking
tags:
- Remote Access
- Encryption
- Multi-Cloud
- IoT
- NAT Traversal
- Identity
- Managed networking
website: https://www.defined.net
---
