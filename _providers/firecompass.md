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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/firecompass/security/firecompass-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/firecompass-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/firecompass/llms/firecompass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firecompass-llms.txt
- group: other
  href: https://artifacts.apis.io/firecompass/hosts/firecompass-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firecompass-hosts.yml
- group: other
  href: https://artifacts.apis.io/firecompass/vendors/firecompass-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firecompass-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firecompass.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://firecompass.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firecompass.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://firecompass.com/press/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.firecompass.com/
- group: company
  title: ''
  type: Blog
  url: https://firecompass.com/blog/
- group: auth
  href: https://artifacts.apis.io/firecompass/security/firecompass-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/firecompass-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/firecompass/security/firecompass-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firecompass-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/firecompass/security/firecompass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firecompass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firecompass.com
coverage:
  checked: '2026-12-01'
  detail: The provider's website offers HTML documentation but no publicly accessible OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://firecompass.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FireCompass is an agentic AI penetration testing platform for web applications and APIs. It discovers every asset, proves exploits, and chains attack paths with under 2% false positive rate. The service helps security teams automate comprehensive testing, prioritize findings, and integrate results into DevSecOps pipelines, enhancing overall security posture.
image: https://firecompass.com/wp-content/uploads/2023/11/FireCompass-Logo-e1779176692998.jpg
layout: provider
modified: '2026-12-01'
name: Firecompass
nav: Providers
network: true
overview: 'Firecompass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Penetration Testing, Artificial Intelligence, and Web Applications.


  Firecompass'' developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 14.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 9.5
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
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Firecompass Domain Security
  slug: firecompass-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Firecompass Vulnerability Disclosure
  slug: firecompass-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Firecompass Trust Center
  slug: firecompass-trust-center
  summary_line: trust center published
slug: firecompass
tags:
- Security
- Penetration Testing
- Artificial Intelligence
- Web Applications
website: https://firecompass.com
---
