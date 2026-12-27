---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: subdomain-app Agentic Access
  operation_count: 1
  slug: subdomain-app-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Find the subdomains of a domain name.
  name: Subdomain API
  slug: subdomain-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/subdomain-app/agentic-access/subdomain-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/subdomain-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/subdomain-app/rate-limits/subdomain-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/subdomain-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/subdomain-app/rules/subdomain-app-rules.yml
  title: ''
  type: Spectral
  url: rules/subdomain-app-rules.yml
- group: design
  href: https://artifacts.apis.io/subdomain-app/errors/subdomain-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/subdomain-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/subdomain-app/conformance/subdomain-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subdomain-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/subdomain-app/hosts/subdomain-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/subdomain-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/subdomain-app/vendors/subdomain-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/subdomain-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://subdomain.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://subdomain.app/privacy
- group: auth
  href: https://artifacts.apis.io/subdomain-app/security/subdomain-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subdomain-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://subdomain.app/
created: '2026-10-31'
description: Subdomain API provides a free, no‑signup JSON API that returns the subdomains associated with any given domain. Leveraging one of the largest publicly available subdomain indexes, the service enables developers and security researchers to automate discovery, enrich threat intelligence, and integrate subdomain enumeration into CI/CD pipelines. The API is publicly accessible via HTTPS GET requests and returns results in a simple JSON array, making it easy to consume in scripts and applications.
image: https://subdomain.app/favicon.svg
layout: provider
modified: '2026-10-31'
name: subdomain-app
nav: Providers
network: true
overview: 'subdomain-app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Sub Domain, Discovery, and Free.


  The subdomain-app catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: subdomain-app Plans Pricing
  plan_count: 0
  slug: subdomain-app-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: subdomain-app Rate Limits
  slug: subdomain-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: subdomain-app API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: subdomain-app-rules
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/subdomain-app/subdomain-app-2026-11-03T143942.png
security:
- kind: authentication
  name: subdomain-app Authentication
  slug: subdomain-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: subdomain-app Domain Security
  slug: subdomain-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: subdomain-app
tags:
- Security
- Sub Domain
- Discovery
- Free
website: https://subdomain.app/
---
