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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lumary/llms/lumary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumary-llms.txt
- group: other
  href: https://artifacts.apis.io/lumary/hosts/lumary-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumary-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumary/vendors/lumary-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumary-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumary.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumary.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://lumary.com/newsroom
- group: auth
  href: https://artifacts.apis.io/lumary/security/lumary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumary.com
coverage:
  checked: '2026-12-15'
  detail: Lumary offers a practice management SaaS platform but provides no public API specifications.
  evidence:
  - status: 200
    url: https://lumary.com
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: Lumary provides an ABA practice management platform built on Salesforce, offering integrated client intake, scheduling, billing, authorizations, and analytics. The solution automates workflows across clinical, operational, and financial functions, helping ABA providers streamline care delivery, improve revenue cycle efficiency, and maintain compliance. Backed by enterprise‑grade security and 99.9% uptime, Lumary connects clinicians, families, and payers in a single cloud system.
image: https://cdn.prod.website-files.com/6a6a8e1acf29ff2750d5169c/6ad0a3582c046e235121f1b9_lumary-us-share-1200x630.jpg
layout: provider
modified: '2026-12-15'
name: Lumary
nav: Providers
network: true
overview: Lumary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include ABA, Practice Management, Healthcare, Software-as-a-Service, and Salesforce.
random_paper: 26
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lumary Domain Security
  slug: lumary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lumary
tags:
- ABA
- Practice Management
- Healthcare
- Software-as-a-Service
- Salesforce
website: https://lumary.com
---
