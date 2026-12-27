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
    mcp_server: verified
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/eaglevirtual/mcp/eaglevirtual-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/eaglevirtual-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/eaglevirtual/hosts/eaglevirtual-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eaglevirtual-hosts.yml
- group: other
  href: https://artifacts.apis.io/eaglevirtual/vendors/eaglevirtual-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eaglevirtual-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eaglevirtual.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://eaglevirtual.com/status
- group: auth
  title: ''
  type: Security
  url: https://eaglevirtual.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eaglevirtual.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://eaglevirtual.com/pricing
- group: auth
  href: https://artifacts.apis.io/eaglevirtual/security/eaglevirtual-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eaglevirtual-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eaglevirtual/security/eaglevirtual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eaglevirtual-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eaglevirtual.com/
- group: docs
  title: ''
  type: Documentation
  url: https://eaglevirtual.com/api
- group: commercial
  href: https://artifacts.apis.io/eaglevirtual/terms/eaglevirtual-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eaglevirtual-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eaglevirtual/privacy/eaglevirtual-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eaglevirtual-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eaglevirtual/eligibility/eaglevirtual-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eaglevirtual-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eaglevirtual/ai-preferences/eaglevirtual-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eaglevirtual-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eaglevirtual/data-license/eaglevirtual-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eaglevirtual-data-license.yml
created: '2026-09-28'
description: 'Eagle Virtual is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://eaglevirtual.com/static/images/og-default.png
layout: provider
modified: '2026-09-28'
name: Eagle Virtual
nav: Providers
network: true
overview: 'Eagle Virtual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Eagle Virtual''s developer surface includes pricing, documentation, and 15 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 41.7
    operational_transparency: 23.8
  previous_composite: 18.4
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/eaglevirtual/eaglevirtual-2026-10-11T104004.png
security:
- kind: domain-security
  name: Eagle Virtual Domain Security
  slug: eaglevirtual-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Eagle Virtual Vulnerability Disclosure
  slug: eaglevirtual-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eaglevirtual
tags:
- Company
website: https://eaglevirtual.com/
---
