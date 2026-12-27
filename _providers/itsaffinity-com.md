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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/itsaffinity-com/llms/itsaffinity-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itsaffinity-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/itsaffinity-com/well-known/itsaffinity-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itsaffinity-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/itsaffinity-com/hosts/itsaffinity-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itsaffinity-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/itsaffinity-com/vendors/itsaffinity-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itsaffinity-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itsaffinity.com/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itsaffinity.com/terms/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://itsaffinity.com/blogs/blog/kyb101
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.itsaffinity.com/product-guides/internal-organizations/sponsor-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.itsaffinity.com/
- group: auth
  href: https://artifacts.apis.io/itsaffinity-com/security/itsaffinity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itsaffinity-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itsaffinity.com
coverage:
  checked: '2026-12-17'
  detail: Documentation is served as JavaScript‑rendered pages with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.itsaffinity.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Affinity provides a compliance and learning management platform that simplifies the management of training needs for teams, offering advanced features such as audit‑ready evidence export, AI‑assisted guidance, and interactive course creation. The platform targets HR, legal, risk, and people‑ops teams seeking streamlined compliance, training, and reporting solutions.
image: https://cdn.prod.website-files.com/64a9b5b311a1b2d91c2e2a01/68ac8f475624f13b7c80ae14_og.jpg
layout: provider
modified: '2026-12-17'
name: Affinity
nav: Providers
network: true
overview: 'Affinity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, Learning, Policy Management, Training, and Artificial Intelligence.


  Affinity''s developer surface includes engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.4
      facet: regulatory
      mean: 18.8
      score: 9.5
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.21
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
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Affinity Domain Security
  slug: itsaffinity-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: itsaffinity-com
tags:
- Compliance
- Learning
- Policy Management
- Training
- Artificial Intelligence
- Risk Management
- Human Resources
website: https://itsaffinity.com
---
