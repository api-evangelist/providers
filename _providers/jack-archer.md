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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/jack-archer/llms/jack-archer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jack-archer-llms.txt
- group: agent
  href: https://artifacts.apis.io/jack-archer/well-known/jack-archer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jack-archer-well-known.yml
- group: other
  href: https://artifacts.apis.io/jack-archer/hosts/jack-archer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jack-archer-hosts.yml
- group: other
  href: https://artifacts.apis.io/jack-archer/vendors/jack-archer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jack-archer-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jackarcher.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jackarcher.com/policies/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://help.jackarcher.com/
- group: auth
  href: https://artifacts.apis.io/jack-archer/security/jack-archer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jack-archer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jack-archer/security/jack-archer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jack-archer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jackarcher.com/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL schema, or other machine-readable contract was found despite probing known API endpoints.
  evidence:
  - status: 404
    url: https://www.jackarcher.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: 'Jack Archer is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://www.jackarcher.com/cdn/shop/files/JA_SocialShareImage_Holiday-2026_V1_894c4089-3a80-4405-8a9a-bea91ea2833c.jpg?v=1793276681
layout: provider
modified: '2026-12-04'
name: Jack Archer
nav: Providers
network: true
overview: 'Jack Archer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel Wear and Tech Pants.


  Jack Archer''s developer surface includes documentation and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 10.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 37.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jack-archer/jack-archer-2026-12-08T221527.png
security:
- kind: domain-security
  name: Jack Archer Domain Security
  slug: jack-archer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jack Archer Vulnerability Disclosure
  slug: jack-archer-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jack-archer
tags:
- Travel Wear
- Tech Pants
website: https://www.jackarcher.com/
---
