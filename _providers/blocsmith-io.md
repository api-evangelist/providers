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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/blocsmith-io/llms/blocsmith-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blocsmith-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/blocsmith-io/well-known/blocsmith-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blocsmith-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/blocsmith-io/hosts/blocsmith-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blocsmith-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/blocsmith-io/vendors/blocsmith-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blocsmith-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blocsmith.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blocsmith.io/privacy
- group: auth
  href: https://artifacts.apis.io/blocsmith-io/security/blocsmith-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blocsmith-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blocsmith.io/
- group: commercial
  href: https://artifacts.apis.io/blocsmith-io/terms/blocsmith-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blocsmith-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blocsmith-io/privacy/blocsmith-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blocsmith-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blocsmith-io/eligibility/blocsmith-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blocsmith-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/blocsmith-io/data-license/blocsmith-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blocsmith-io-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: API reference redirects to login page, no machine-readable spec found.
  evidence:
  - status: 307
    url: https://www.blocsmith.io/api
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Blocsmith provides an AI-powered website builder that lets users describe their business in natural language, then automatically designs, builds, and maintains a fully functional website. It handles real content, brand colors, SEO, analytics, and ongoing updates, offering a hands‑off solution for businesses seeking an online presence without technical effort. The platform emphasizes conversational input, rapid deployment, and continuous care, positioning itself as a modern, AI‑driven alternative to traditional web development services.
layout: provider
modified: '2026-11-02'
name: Blocsmith
nav: Providers
network: true
overview: Blocsmith is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, No-Code, Software-as-a-Service, and Automation.
random_paper: 26
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blocsmith Domain Security
  slug: blocsmith-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blocsmith-io
tags:
- Artificial Intelligence
- Website Builder
- No-Code
- Software-as-a-Service
- Automation
website: https://www.blocsmith.io/
---
