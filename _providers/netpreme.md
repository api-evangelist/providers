---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/netpreme/authentication/netpreme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netpreme-authentication.yml
- group: other
  href: https://artifacts.apis.io/netpreme/hosts/netpreme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netpreme-hosts.yml
- group: other
  href: https://artifacts.apis.io/netpreme/vendors/netpreme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netpreme-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netpreme.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netpreme.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://netpreme.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.netpreme.com/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.netpreme.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/netpreme
- group: auth
  href: https://artifacts.apis.io/netpreme/security/netpreme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netpreme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netpreme.com
- group: commercial
  href: https://artifacts.apis.io/netpreme/terms/netpreme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/netpreme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/netpreme/privacy/netpreme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/netpreme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/netpreme/eligibility/netpreme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/netpreme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/netpreme/ai-preferences/netpreme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/netpreme-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/netpreme/data-license/netpreme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/netpreme-data-license.yml
created: '2026-10-24'
description: 'Netpreme is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by boldstart-ventures) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-24'
name: Netpreme
nav: Providers
network: true
overview: 'Netpreme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Memory Systems, AI Compute, MPU, Inference Hardware, and GPU Memory.


  Netpreme''s developer surface includes authentication, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 17.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.9
  coverage:
    artifact_dirs: 15
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 35.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netpreme/netpreme-2026-11-03T140132.png
security:
- kind: authentication
  name: Netpreme Authentication
  slug: netpreme-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Netpreme Domain Security
  slug: netpreme-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: netpreme
tags:
- Memory Systems
- AI Compute
- MPU
- Inference Hardware
- GPU Memory
- Silicon
website: https://netpreme.com
---
