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
- group: auth
  title: ''
  type: Compliance
  url: https://trust.alliants.com/
- group: agent
  href: https://artifacts.apis.io/alliants/llms/alliants-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alliants-llms.txt
- group: other
  href: https://artifacts.apis.io/alliants/hosts/alliants-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alliants-hosts.yml
- group: other
  href: https://artifacts.apis.io/alliants/vendors/alliants-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alliants-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alliants.com/documents/privacy-notice
- group: other
  title: ''
  type: Leadership
  url: https://www.alliants.com/team/nick-daniels
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Alliants
- group: auth
  href: https://artifacts.apis.io/alliants/security/alliants-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alliants-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alliants/security/alliants-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alliants-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alliants.com/
- group: company
  title: ''
  type: Blog
  url: https://www.alliants.com/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alliants.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.alliants.com/contact-us
- group: other
  href: https://artifacts.apis.io/alliants/compliance/alliants-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alliants-compliance.yml
coverage:
  checked: '2026-10-27'
  detail: No developer documentation or machine‑readable API specifications were found on the site.
  evidence:
  - status: 404
    url: https://www.alliants.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Alliants provides a cloud‑based platform that enables hotels and hospitality venues to deliver seamless digital guest experiences. Their solutions include contactless digital keys, AI‑driven concierge services, mobile payments, guest apps, and analytics that help operators improve efficiency, increase revenue, and boost Net Promoter Scores. Alliants integrates with existing property management systems and offers a suite of APIs for managing access, payments, and guest communications, positioning itself as a modern, SaaS‑enabled hospitality technology provider.
image: https://cdn.prod.website-files.com/5f2918148c65b546689afb4b/6850338c3446ba11cb6358a7_d50640a3e594ef3cca65e7f01fc151a2_Smolboy.png
layout: provider
modified: '2026-10-27'
name: Alliants
nav: Providers
network: true
overview: 'Alliants is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Software-as-a-Service, Digital Keys, and Guest Experience.


  Alliants'' developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alliants/alliants-2026-11-03T120645.png
security:
- kind: domain-security
  name: Alliants Domain Security
  slug: alliants-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Alliants Trust Center
  slug: alliants-trust-center
  summary_line: ISO 27001, PCI DSS
slug: alliants
tags:
- Company
- Hospitality
- Software-as-a-Service
- Digital Keys
- Guest Experience
website: https://www.alliants.com/
---
