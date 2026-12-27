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
- description: API for Inspectiv security testing platform (no public machine‑readable spec found)
  name: Inspectiv API
  slug: inspectiv-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/inspectiv/security/inspectiv-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/inspectiv-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/inspectiv/conformance/inspectiv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inspectiv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inspectiv/llms/inspectiv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inspectiv-llms.txt
- group: auth
  href: https://artifacts.apis.io/inspectiv/well-known/inspectiv-client-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inspectiv-client-security.txt
- group: agent
  href: https://artifacts.apis.io/inspectiv/well-known/inspectiv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inspectiv-well-known.yml
- group: other
  href: https://artifacts.apis.io/inspectiv/hosts/inspectiv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inspectiv-hosts.yml
- group: other
  href: https://artifacts.apis.io/inspectiv/vendors/inspectiv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inspectiv-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inspectiv.com/
- group: auth
  href: https://artifacts.apis.io/inspectiv/security/inspectiv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inspectiv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inspectiv/security/inspectiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspectiv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inspectiv.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.inspectiv.com/platform
- group: docs
  title: ''
  type: APIReference
  url: https://www.inspectiv.com/solutions/api-security-testing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inspectiv.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inspectiv.com/legal/customer-terms-conditions
- group: company
  title: ''
  type: Blog
  url: https://www.inspectiv.com/insights
- group: operate
  title: ''
  type: Contact
  url: https://www.inspectiv.com/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://www.inspectiv.com/mcp
  - status: 403
    url: https://inspectiv.com/mcp
  - status: 200
    url: https://www.inspectiv.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Inspectiv provides an AI‑enabled adaptive security testing platform that unifies bug bounty, penetration testing, feature testing and vulnerability disclosure programs. Founded in 2018, it helps organizations reduce noise, accelerate remediation and stay compliant through continuous threat exposure management and expert‑validated findings.
layout: provider
modified: '2026-12-04'
name: Inspectiv
nav: Providers
network: true
overview: 'Inspectiv is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security Testing, Bug Bounty, Penetration Testing, Feature Testing, and Vulnerability Disclosure Program.


  Inspectiv''s developer surface includes documentation, API reference, engineering blog, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 60.7
    operational_transparency: 23.8
  previous_composite: 20.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inspectiv/inspectiv-2026-12-08T220742.png
security:
- kind: domain-security
  name: Inspectiv Domain Security
  slug: inspectiv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Inspectiv Vulnerability Disclosure
  slug: inspectiv-vulnerability-disclosure
  summary_line: no policy recorded
slug: inspectiv
tags:
- Security Testing
- Bug Bounty
- Penetration Testing
- Feature Testing
- Vulnerability Disclosure Program
- Continuous Threat Exposure Management
website: https://www.inspectiv.com
---
