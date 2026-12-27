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
  href: https://artifacts.apis.io/taxact-com/llms/taxact-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taxact-com-llms.txt
- group: other
  href: https://artifacts.apis.io/taxact-com/hosts/taxact-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taxact-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/taxact-com/vendors/taxact-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taxact-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taxact.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.taxact.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.taxact.com/auth/create-account
- group: auth
  title: ''
  type: Security
  url: https://www.taxact.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taxact.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.taxact.com/press/business
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.taxact.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://blog.taxact.com/
- group: auth
  href: https://artifacts.apis.io/taxact-com/security/taxact-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taxact-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taxact-com/security/taxact-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxact-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taxact.com/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable at the provider's API host.
  evidence:
  - status: dns_error
    url: https://api.taxact.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: 'taxact-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://images.ctfassets.net/j9e1b5ly4280/7D8jtsyid4iHCHl4vFuRHM/0d4ada1b40a55b406baf89942e809328/TY19-ShareImage.jpg
layout: provider
modified: '2026-11-25'
name: taxact-com
nav: Providers
network: true
overview: 'taxact-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  taxact-com''s developer surface includes support, signup flow, changelog, engineering blog, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 13.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 39.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: taxact-com Domain Security
  slug: taxact-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: taxact-com Vulnerability Disclosure
  slug: taxact-com-vulnerability-disclosure
  summary_line: Hackerone
slug: taxact-com
tags:
- Company
website: https://taxact.com/
---
