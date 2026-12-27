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
- group: auth
  href: https://artifacts.apis.io/netsec/well-known/netsec-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netsec-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://netsec.it/cvd-policy
- group: agent
  href: https://artifacts.apis.io/netsec/llms/netsec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netsec-llms.txt
- group: auth
  href: https://artifacts.apis.io/netsec/well-known/netsec-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netsec-security.txt
- group: auth
  href: https://artifacts.apis.io/netsec/well-known/netsec-netsec-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netsec-netsec-security.txt
- group: agent
  href: https://artifacts.apis.io/netsec/well-known/netsec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netsec-well-known.yml
- group: other
  href: https://artifacts.apis.io/netsec/hosts/netsec-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/netsec-hosts.yml
- group: other
  href: https://artifacts.apis.io/netsec/vendors/netsec-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/netsec-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.netsec.it/trust-center
- group: auth
  href: https://artifacts.apis.io/netsec/security/netsec-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netsec-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netsec/security/netsec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netsec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.netsec.it/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.netsec.it/contact
- group: docs
  title: ''
  type: Documentation
  url: https://www.netsec.it/services
- group: docs
  title: ''
  type: APIReference
  url: https://www.netsec.it/services
- group: start
  title: ''
  type: GettingStarted
  url: https://www.netsec.it/services/incident-response
- group: operate
  title: ''
  type: Support
  url: https://www.netsec.it/contact
- group: company
  title: ''
  type: Blog
  url: https://www.netsec.it/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/netsec-it
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netsec.it/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Netsec.it provides only a corporate website with no developer program or public API documentation.
  evidence:
  - status: 200
    url: https://www.netsec.it/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Netsec is an AI‑native IT and security operator offering end‑to‑end management of devices, threat protection, and incident response. Founded by industry veterans, the company provides automated security operations combined with senior experts to secure enterprises of any size. Backed by Partech, Netsec delivers a unified platform that integrates device management, monitoring, and rapid response, aiming to make enterprise‑grade cybersecurity accessible and efficient for organizations worldwide.
image: https://netsec.it/opengraph-image
layout: provider
modified: '2026-12-23'
name: Netsec
nav: Providers
network: true
overview: 'Netsec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, IT Operations, Artificial Intelligence, and Cloud.


  Netsec''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 20.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Netsec Domain Security
  slug: netsec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Netsec Vulnerability Disclosure
  slug: netsec-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: netsec
tags:
- Company
- Security
- IT Operations
- Artificial Intelligence
- Cloud
website: https://www.netsec.it/
---
