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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://clover.security/
- group: other
  title: ''
  type: Platform
  url: https://clover.security/platform/
- group: company
  title: ''
  type: Blog
  url: https://clover.security/blog
- group: operate
  title: ''
  type: Support
  url: https://clover.security/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clover.security/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clover.security/privacy-policy
- group: auth
  href: https://artifacts.apis.io/clover-security/security/clover-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clover-security-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.clover.security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clover-security
- group: auth
  href: https://artifacts.apis.io/clover-security/security/clover-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clover-security-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clover-security/terms/clover-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clover-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clover-security/privacy/clover-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clover-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clover-security/eligibility/clover-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clover-security-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clover-security/data-license/clover-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clover-security-data-license.yml
created: '2026-07-17'
description: Clover Security is a Tel Aviv-based product security company (founded 2023) that builds design-led AI security agents for the software development lifecycle. Its agents plug into the tools engineering teams already use — GitHub, Cursor, Confluence, Jira, and Slack — to automate security design reviews, run continuous threat modeling, detect design-to-implementation drift, and keep agentic and spec-driven development secure by default. Clover has raised $36M from Notable Capital, Team8, and Silicon Valley CISO Investments, serving enterprise, fintech, and banking customers including Lemonade, Plaid, Notion, Udemy, and ServiceTitan. This profile was surfaced as a portfolio company of ggv-capital and enriched from the company's public web surface; Clover exposes no public developer API at this time.
image: https://clover.security/wp-content/uploads/2026/02/home-og-clover.jpg
layout: provider
modified: '2026-07-18'
name: Clover Security
nav: Providers
network: true
overview: 'Clover Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Product Security, Application Security, and Artificial Intelligence.


  Clover Security''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clover-security/clover-security-2026-07-25T205736.png
security:
- kind: domain-security
  name: Clover Security Domain Security
  slug: clover-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Clover Security Trust Center
  slug: clover-security-trust-center
  summary_line: SOC 2 Type 2
slug: clover-security
tags:
- Company
- Security
- Product Security
- Application Security
- Artificial Intelligence
- DevSecOps
- Threat Modeling
website: https://clover.security/
---
