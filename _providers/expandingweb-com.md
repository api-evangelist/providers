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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ExpandingWeb provides agentic commerce suite APIs documented at https://expandingweb.com/docs.
  name: ExpandingWeb API
  slug: expandingweb-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/expandingweb-com/mcp/expandingweb-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/expandingweb-com-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/expandingweb-com/hosts/expandingweb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/expandingweb-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://expandingweb.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.expandingweb.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://expandingweb.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marcinsdance
- group: docs
  title: ''
  type: Documentation
  url: https://expandingweb.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://expandingweb.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/expandingweb-com/security/expandingweb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expandingweb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://expandingweb.com/
- group: commercial
  href: https://artifacts.apis.io/expandingweb-com/terms/expandingweb-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/expandingweb-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/expandingweb-com/privacy/expandingweb-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/expandingweb-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/expandingweb-com/eligibility/expandingweb-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/expandingweb-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/expandingweb-com/ai-preferences/expandingweb-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/expandingweb-com-ai-preferences.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation is HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://expandingweb.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: 'expandingweb-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://expandingweb.com/img/og-agentic.png
layout: provider
modified: '2026-10-30'
name: expandingweb-com
nav: Providers
network: true
overview: 'expandingweb-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  expandingweb-com''s developer surface includes support, documentation, getting-started guide, and 11 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/expandingweb-com/expandingweb-com-2026-11-03T131737.png
security:
- kind: domain-security
  name: expandingweb-com Domain Security
  slug: expandingweb-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: expandingweb-com
tags:
- Company
website: https://expandingweb.com/
---
