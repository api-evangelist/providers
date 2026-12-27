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
- group: other
  href: https://artifacts.apis.io/academia/hosts/academia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/academia-hosts.yml
- group: other
  href: https://artifacts.apis.io/academia/vendors/academia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/academia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/academia/security/academia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/academia-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.academia.edu/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/academia/security/academia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/academia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.academia.edu/
- group: operate
  title: ''
  type: Support
  url: https://support.academia.edu/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/academia-edu
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.academia.edu/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.academia.edu/privacy
- group: auth
  href: https://artifacts.apis.io/academia/well-known/academia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/academia-security.txt
- group: agent
  href: https://artifacts.apis.io/academia/well-known/academia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/academia-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/academia/terms/academia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/academia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/academia/privacy/academia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/academia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/academia/eligibility/academia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/academia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/academia/ai-preferences/academia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/academia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/academia/data-license/academia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/academia-data-license.yml
created: '2026-08-06'
description: Academia (Academia.edu, Academia Inc.) is a San Francisco based platform for sharing and discovering academic research, founded in 2008 by Richard Price. Registered researchers upload papers, build public profiles, follow research interests and track readership analytics across a corpus of tens of millions of documents, and the company also runs the Academia journals program and sells Academia Premium subscriptions for advanced search, mentions, reader analytics and bulk PDF downloads. Academia publishes no public developer program, API reference or machine-readable specification; the /v0 JSON endpoints its own web client calls are explicitly disallowed to crawlers in robots.txt. It does publish an RFC 9116 security.txt with a named security contact and a disclosure posture, and a long per-crawler robots.txt that names AI and agent user-agents individually.
image: https://www.academia.edu/favicon.ico
layout: provider
modified: '2026-08-06'
name: Academia
nav: Providers
network: true
overview: 'Academia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Academic Research, Research Papers, Scholarly Publishing, and Higher Education.


  Academia''s developer surface includes support and 16 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 18.4
      score: 21.9
      weight: 0.15
    base: 14.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/academia/academia-2026-08-07T160744.png
security:
- kind: domain-security
  name: Academia Domain Security
  slug: academia-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Academia Vulnerability Disclosure
  slug: academia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: academia
tags:
- Company
- Academic Research
- Research Papers
- Scholarly Publishing
- Higher Education
- Open Access
- Academic Social Network
- Preprints
- Research Discovery
website: https://www.academia.edu/
---
