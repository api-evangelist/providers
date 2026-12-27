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
- description: Automate servicing, claims and sales operations with enterprise‑grade agentic AI built for insurance carriers.
  name: Strada Platform API
  slug: strada-platform-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/getstrada/hosts/getstrada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getstrada-hosts.yml
- group: other
  href: https://artifacts.apis.io/getstrada/vendors/getstrada-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getstrada-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getstrada.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getstrada
- group: auth
  href: https://artifacts.apis.io/getstrada/security/getstrada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getstrada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getstrada.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.getstrada.com/platform
- group: company
  title: ''
  type: Blog
  url: https://www.getstrada.com/blog
- group: company
  title: ''
  type: About
  url: https://www.getstrada.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.getstrada.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getstrada.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getstrada.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/getstrada/terms/getstrada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getstrada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getstrada/privacy/getstrada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getstrada-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getstrada/eligibility/getstrada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getstrada-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getstrada/ai-preferences/getstrada-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getstrada-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getstrada/data-license/getstrada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getstrada-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: Home and platform pages are JavaScript‑rendered single‑page apps with no static OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.getstrada.com/
  - status: 200
    url: https://www.getstrada.com/platform
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-20'
description: Strada provides AI‑powered phone, email, and chat automation for insurance carriers, brokers, TPAs and MGAs. Their platform automates claims processing, servicing, billing, and policy administration across existing carrier systems without requiring APIs. Strada’s agents handle end‑to‑end insurance operations, integrating with legacy portals to increase efficiency and reduce manual work. The company serves major insurers and offers a browser‑automation layer that enables insurers to modernize workflows while preserving their current technology stack.
image: https://www.getstrada.com/assets/meta/meta-86e8c87b.png
layout: provider
modified: '2026-10-20'
name: Strada
nav: Providers
network: true
overview: 'Strada is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Insurance, Automation, and Platform.


  Strada''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.29
      facet: regulatory
      mean: 16.6
      score: 14.7
      weight: 0.15
    base: 16.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.98
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getstrada/getstrada-2026-11-03T132802.png
security:
- kind: domain-security
  name: Strada Domain Security
  slug: getstrada-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getstrada
tags:
- Company
- Artificial Intelligence
- Insurance
- Automation
- Platform
website: https://www.getstrada.com/
---
