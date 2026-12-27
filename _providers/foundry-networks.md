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
- description: API for Foundry Networks (no public machine-readable contract discovered)
  name: Foundry Networks API
  slug: foundry-networks-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://foundrynet.com/privacy/
- group: agent
  href: https://artifacts.apis.io/foundry-networks/llms/foundry-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foundry-networks-llms.txt
- group: auth
  href: https://artifacts.apis.io/foundry-networks/well-known/foundry-networks-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foundry-networks-www-security.txt
- group: auth
  href: https://artifacts.apis.io/foundry-networks/well-known/foundry-networks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foundry-networks-security.txt
- group: agent
  href: https://artifacts.apis.io/foundry-networks/well-known/foundry-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foundry-networks-well-known.yml
- group: other
  href: https://artifacts.apis.io/foundry-networks/hosts/foundry-networks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foundry-networks-hosts.yml
- group: other
  href: https://artifacts.apis.io/foundry-networks/vendors/foundry-networks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foundry-networks-vendors.yml
- group: auth
  href: https://artifacts.apis.io/foundry-networks/security/foundry-networks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foundry-networks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foundry-networks/security/foundry-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundry-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foundrynet.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundrynet.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foundrynet.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://foundrynet.com/contact/
created: '2026-12-16'
description: Foundry Networks provides vendor‑neutral guides and an archive for its historic networking hardware, covering load balancing, switching, routing, and monitoring. The site offers detailed documentation, configuration examples, and product line histories for network engineers and IT professionals seeking legacy Foundry equipment information.
image: https://foundrynet.com/img/site.d52a76f95b-og.jpg
layout: provider
modified: '2026-12-16'
name: Foundry Networks
nav: Providers
network: true
overview: 'Foundry Networks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, Legacy, Documentation, and Guides.


  Foundry Networks'' developer surface includes support and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 13.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Foundry Networks Domain Security
  slug: foundry-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Foundry Networks Vulnerability Disclosure
  slug: foundry-networks-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: foundry-networks
tags:
- Company
- Networking
- Legacy
- Documentation
- Guides
website: https://foundrynet.com
---
