---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/clearsense/plans/clearsense-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearsense-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clearsense/conformance/clearsense-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearsense-conformance.yml
- group: other
  href: https://artifacts.apis.io/clearsense/hosts/clearsense-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clearsense-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearsense/vendors/clearsense-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clearsense-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://clearsense.com/resources/news
- group: auth
  href: https://artifacts.apis.io/clearsense/security/clearsense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearsense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clearsense.com
- group: docs
  title: ''
  type: Documentation
  url: https://clearsense.com/resources
- group: operate
  title: ''
  type: Support
  url: https://clearsense.com/contact
- group: company
  title: ''
  type: Blog
  url: https://clearsense.com/resources/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearsense.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/clearsense/privacy/clearsense-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearsense-privacy-policy.yml
coverage:
  checked: '2026-10-09'
  detail: Clearsense provides a public developer portal but no machine‑readable API specification (OpenAPI/GraphQL/AsyncAPI) is published.
  evidence:
  - status: 200
    url: https://clearsense.com/resources
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Clearsense provides an enterprise healthcare data platform that enables organizations to unify, archive, and manage large volumes of clinical and operational data. Their solutions include data archiving, managed services, and research acceleration tools, helping healthcare providers improve cost savings, revenue recovery, and data accessibility across multiple systems. The company serves hundreds of hospitals and health systems, offering cloud‑native, scalable platforms for data integration, analytics, and compliance.
image: https://clearsense.com/hubfs/clearsense_logo_t3.png
layout: provider
modified: '2026-10-08'
name: Clearsense
nav: Providers
network: true
overview: 'Clearsense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Data Platform, Cloud, and Enterprise.


  Clearsense''s developer surface includes documentation, support, engineering blog, and 9 more developer resources.'
plans:
- name: Clearsense Plans Pricing
  plan_count: 1
  slug: clearsense-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 16.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearsense/clearsense-2026-11-03T124351.png
security:
- kind: domain-security
  name: Clearsense Domain Security
  slug: clearsense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clearsense
tags:
- Company
- Healthcare
- Data Platform
- Cloud
- Enterprise
website: https://clearsense.com
---
