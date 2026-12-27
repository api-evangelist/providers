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
api_count: 1
apis:
- description: NetSPI provides a security platform with APIs for penetration testing, vulnerability management, and security assessments.
  name: NetSPI API
  slug: netspi-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.netspi.com/trust/
- group: auth
  href: https://artifacts.apis.io/netspi/security/netspi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/netspi-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/netspi/llms/netspi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netspi-llms.txt
- group: auth
  href: https://artifacts.apis.io/netspi/well-known/netspi-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netspi-help-security.txt
- group: agent
  href: https://artifacts.apis.io/netspi/well-known/netspi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netspi-well-known.yml
- group: other
  href: https://artifacts.apis.io/netspi/hosts/netspi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netspi-hosts.yml
- group: other
  href: https://artifacts.apis.io/netspi/vendors/netspi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netspi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.netspi.com/esc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netspi.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.netspi.com/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NetSPI
- group: auth
  href: https://artifacts.apis.io/netspi/security/netspi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netspi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netspi/security/netspi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netspi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netspi/security/netspi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netspi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.netspi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.netspi.com/resources/
- group: company
  title: ''
  type: Blog
  url: https://www.netspi.com/blog/technical-blog/
- group: docs
  title: ''
  type: APIReference
  url: https://www.netspi.com/resources/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.netspi.com/the-netspi-platform/
coverage:
  checked: '2026-12-16'
  detail: Resources page provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://www.netspi.com/resources/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: NetSPI provides proactive cybersecurity services, including Penetration Testing as a Service (PTaaS), Application Security Management (ASM), and Breach and Attack Simulation (BAS). Their platform offers automated testing, continuous security assessments, and expert consulting to help organizations identify and remediate vulnerabilities across web, API, mobile, cloud, and OT environments.
image: https://www.netspi.com/wp-content/uploads/2024/04/Home-Page_Social.webp
layout: provider
modified: '2026-12-16'
name: NetSPI
nav: Providers
network: true
overview: 'NetSPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Penetration Testing, PTaaS, Application Security, and API Security.


  NetSPI''s developer surface includes support, documentation, engineering blog, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 20.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NetSPI Domain Security
  slug: netspi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: NetSPI Vulnerability Disclosure
  slug: netspi-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: NetSPI Trust Center
  slug: netspi-trust-center
  summary_line: SOC 2, GDPR
slug: netspi
tags:
- Cybersecurity
- Penetration Testing
- PTaaS
- Application Security
- API Security
website: https://www.netspi.com/
---
