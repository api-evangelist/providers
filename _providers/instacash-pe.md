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
- description: Instacash (Instacash PE) provides financial services API as described on their developer portal.
  name: Instacash PE API
  slug: instacash-pe-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://reevalua.com/
- group: agent
  href: https://artifacts.apis.io/instacash-pe/llms/instacash-pe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instacash-pe-llms.txt
- group: other
  href: https://artifacts.apis.io/instacash-pe/hosts/instacash-pe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instacash-pe-hosts.yml
- group: other
  href: https://artifacts.apis.io/instacash-pe/vendors/instacash-pe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instacash-pe-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reevalua.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reevalua.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://reevalua.com/blog
- group: auth
  href: https://artifacts.apis.io/instacash-pe/security/instacash-pe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/instacash-pe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/instacash-pe/security/instacash-pe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instacash-pe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instacash.pe
- group: commercial
  href: https://artifacts.apis.io/instacash-pe/terms/instacash-pe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instacash-pe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instacash-pe/privacy/instacash-pe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instacash-pe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instacash-pe/compliance/instacash-pe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/instacash-pe-compliance.yml
- group: other
  href: https://artifacts.apis.io/instacash-pe/eligibility/instacash-pe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instacash-pe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/instacash-pe/data-license/instacash-pe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instacash-pe-data-license.yml
coverage:
  checked: '2026-10-25'
  detail: Developer portal redirects to reevalua.com with JavaScript‑rendered pages, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://reevalua.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-25'
description: 'PreAuth (Instacash) is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by 500-global) and added to the network as a stub for full-pipeline profiling.'
image: https://reevalua.com/img/new/thumb-b2c.png
layout: provider
modified: '2026-10-25'
name: PreAuth (Instacash)
nav: Providers
network: true
overview: 'PreAuth (Instacash) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  PreAuth (Instacash)''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instacash-pe/instacash-pe-2026-11-03T133839.png
security:
- kind: domain-security
  name: PreAuth (Instacash) Domain Security
  slug: instacash-pe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PreAuth (Instacash) Trust Center
  slug: instacash-pe-trust-center
  summary_line: SOC 2, ISO 27001
slug: instacash-pe
tags:
- Company
website: https://instacash.pe
---
