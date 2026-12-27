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
- group: other
  href: https://artifacts.apis.io/arya/hosts/arya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arya-hosts.yml
- group: other
  href: https://artifacts.apis.io/arya/vendors/arya-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arya-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arya.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arya.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://arya.ai/blog
- group: auth
  href: https://artifacts.apis.io/arya/security/arya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arya.ai/
- group: commercial
  href: https://artifacts.apis.io/arya/terms/arya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arya/privacy/arya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arya/eligibility/arya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arya/ai-preferences/arya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arya/data-license/arya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arya-data-license.yml
coverage:
  checked: 2026-09-26
  detail: No OpenAPI or other machine‑readable spec found; all probe URLs on api.arya.ai returned 404.
  evidence:
  - status: 404
    url: https://api.arya.ai/openapi.json
  - status: 404
    url: https://api.arya.ai/openapi.yaml
  - status: 404
    url: https://api.arya.ai/swagger.json
  - status: 404
    url: https://api.arya.ai/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Arya.ai provides enterprise‑grade AI solutions for banking, insurance and lending, offering an API platform (Apex), AI models, and tools for cash‑flow forecasting, document processing, and more. The company aims to democratize AI innovation, delivering scalable, secure APIs and an AI operating system to help businesses integrate advanced intelligence into their workflows.
image: https://cdn.prod.website-files.com/66f4fc38efdfb829fb67bd5c/68554f33b5c891a3ff03582f_HOMEPAGE.png
layout: provider
modified: '2026-09-26'
name: Arya
nav: Providers
network: true
overview: 'Arya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Banking, Insurance, and Lending.


  Arya''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 16.6
      score: 8.1
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arya/arya-2026-10-11T100448.png
security:
- kind: domain-security
  name: Arya Domain Security
  slug: arya-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arya
tags:
- Artificial Intelligence
- Enterprise
- Banking
- Insurance
- Lending
website: https://arya.ai/
---
