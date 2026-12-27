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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://wcagc.com/security
- group: agent
  href: https://artifacts.apis.io/wcagc-com/llms/wcagc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wcagc-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/wcagc-com/well-known/wcagc-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wcagc-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wcagc-com/well-known/wcagc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wcagc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wcagc-com/hosts/wcagc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wcagc-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wcagc-com/security/wcagc-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wcagc-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wcagc-com/security/wcagc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wcagc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wcagc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wcagc.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://wcagc.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wcagc.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wcagc.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://wcagc.com/contact
- group: company
  title: ''
  type: Blog
  url: https://wcagc.com/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WCAG-Compliance
created: '2026-11-28'
description: 'wcagc-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://wcagc.com/og/landing.png
layout: provider
modified: '2026-11-28'
name: WCAGC
nav: Providers
network: true
overview: 'WCAGC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accessibility, Compliance, Software-as-a-Service, and Accessibility Testing.


  WCAGC''s developer surface includes documentation, pricing, support, engineering blog, and 11 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 4.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WCAGC Domain Security
  slug: wcagc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WCAGC Vulnerability Disclosure
  slug: wcagc-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wcagc-com
tags:
- Accessibility
- Compliance
- Software-as-a-Service
- Accessibility Testing
website: https://wcagc.com/
---
